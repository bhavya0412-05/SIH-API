"""
Flask API for NAMASTE/ICD-11 TM2 Mapping System
This backend provides GET-only APIs for medical code mappings
"""

import os
import math
from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()
app = Flask(__name__)
CORS(app)  # Enable CORS for frontend communication

# Database configuration
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'database': os.getenv('DB_NAME', 'namaste_icd11'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'port': int(os.getenv('DB_PORT', 3306))
}

# Optional: use Unix socket if provided (helps with local MySQL auth on macOS/Linux)
DB_SOCKET = os.getenv('DB_SOCKET', '').strip()
if DB_SOCKET:
    # mysql-connector will use the unix_socket when provided
    DB_CONFIG['unix_socket'] = DB_SOCKET

# Configure Gemini AI
GEMINI_API_KEY = os.getenv('DISEASE_API_KEY', '')
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

def get_db_connection():
    """
    Create and return a database connection
    Returns None if connection fails
    """
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def execute_query(query, params=None, fetch_one=False, fetch_all=True):
    """
    Execute a database query and return results
    
    Args:
        query (str): SQL query to execute
        params (tuple): Parameters for the query
        fetch_one (bool): Return single row if True
        fetch_all (bool): Return all rows if True
    
    Returns:
        dict: Query results or error message
    """
    connection = get_db_connection()
    if not connection:
        return {"error": "Database connection failed"}
    
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(query, params or ())
        
        if fetch_one:
            result = cursor.fetchone()
        elif fetch_all:
            result = cursor.fetchall()
        else:
            result = {"success": True}
            
        return {"data": result, "success": True}
    
    except Error as e:
        return {"error": str(e), "success": False}
    
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

@app.route('/')
def home():
    """
    Home endpoint - Serve the main application
    """
    return render_template('index.html')

@app.route('/api')
def api_info():
    """
    API information endpoint
    """
    return jsonify({
        "message": "NAMASTE/ICD-11 TM2 Mapping API",
        "version": "1.0",
        "endpoints": [
            "GET /mappings?page=<page>",
            "GET /mappings/<id>",
            "GET /counts",
            "GET /search?q=<query>"
        ]
    })

@app.route('/mappings')
def get_mappings():
    """
    Get paginated list of all mappings
    Query params: page (default: 1), system (optional filter)
    Returns: 15 mappings per page
    """
    page = request.args.get('page', 1, type=int)
    system_filter = request.args.get('system', '').strip()
    per_page = 15
    offset = (page - 1) * per_page
    
    # Build query with optional system filter
    where_clause = ""
    count_params = ()
    
    if system_filter:
        where_clause = "WHERE ayush_system = %s"
        count_params = (system_filter,)
    
    # Get total count for pagination info
    count_query = f"SELECT COUNT(*) as total FROM ayush_icd_mappings {where_clause}"
    count_result = execute_query(count_query, count_params, fetch_one=True)
    
    if not count_result.get("success"):
        return jsonify({"error": "Failed to get total count"}), 500
    
    total_records = count_result["data"]["total"] if count_result["data"] else 0
    total_pages = math.ceil(total_records / per_page)
    
    # Get paginated mappings (adapted to ayush_icd_mappings schema)
    mappings_query = f"""
        SELECT id, ayush_term, ayush_system, modern_correlate, icd_10_code, icd_11_code
        FROM ayush_icd_mappings
        {where_clause}
        ORDER BY id
        LIMIT %s OFFSET %s
    """
    
    mappings_params = count_params + (per_page, offset)
    result = execute_query(mappings_query, mappings_params)
    
    if not result.get("success"):
        return jsonify({"error": result.get("error", "Query failed")}), 500
    
    return jsonify({
        "data": result["data"] or [],
        "pagination": {
            "current_page": page,
            "per_page": per_page,
            "total_records": total_records,
            "total_pages": total_pages,
            "has_next": page < total_pages,
            "has_prev": page > 1
        },
        "filter": {
            "system": system_filter or None
        }
    })

@app.route('/mappings/<int:mapping_id>')
def get_mapping_details(mapping_id):
    """
    Get detailed information for a specific mapping
    
    Args:
        mapping_id (int): ID of the mapping to retrieve
    """
    # Fetch a single mapping by ID (fields adapted to ayush_icd_mappings schema)
    query = """
        SELECT id, ayush_term, ayush_system, modern_correlate, icd_10_code, icd_11_code
        FROM ayush_icd_mappings
        WHERE id = %s
    """
    
    result = execute_query(query, (mapping_id,), fetch_one=True)
    
    if not result.get("success"):
        return jsonify({"error": result.get("error", "Query failed")}), 500
    
    if not result["data"]:
        return jsonify({"error": "Mapping not found"}), 404
    
    return jsonify({"data": result["data"]})

@app.route('/counts')
def get_counts():
    """
    Get total counts per system type
    Returns: Count of mappings grouped by system_type
    """
    query = """
        SELECT 
            ayush_system,
            COUNT(*) as count
        FROM ayush_icd_mappings
        GROUP BY ayush_system
        ORDER BY ayush_system
    """
    
    result = execute_query(query)
    
    if not result.get("success"):
        return jsonify({"error": result.get("error", "Query failed")}), 500
    
    # Also get total count
    total_query = "SELECT COUNT(*) as total FROM ayush_icd_mappings"
    total_result = execute_query(total_query, fetch_one=True)
    
    total_count = 0
    if total_result.get("success") and total_result["data"]:
        total_count = total_result["data"]["total"]
    
    return jsonify({
        "data": result["data"] or [],
        "total_mappings": total_count
    })

@app.route('/chat/gemini')
def chat_with_gemini():
    """
    Chat with Gemini AI for medical advice
    Query params: message (required)
    """
    message = request.args.get('message', '').strip()
    
    if not message:
        return jsonify({"error": "Message parameter is required"}), 400
    
    if not GEMINI_API_KEY:
        return jsonify({"error": "Gemini API key not configured"}), 500
    
    try:
        print(f"Gemini API Key configured: {'Yes' if GEMINI_API_KEY else 'No'}")
        print(f"Message received: {message}")
        
        # Initialize the model (using available model names from the list)
        model_names = [
            'models/gemini-2.5-flash',
            'models/gemini-2.5-pro', 
            'models/gemini-2.0-flash',
            'models/gemini-pro-latest',
            'models/gemini-flash-latest'
        ]
        model = None
        
        for model_name in model_names:
            try:
                model = genai.GenerativeModel(model_name)
                print(f"Successfully initialized model: {model_name}")
                break
            except Exception as e:
                print(f"Failed to initialize {model_name}: {e}")
                continue
        
        if not model:
            raise Exception("No available models found")
        
        # Create a detailed prompt for medical consultation
        prompt = f"""You are a medical AI assistant specializing in AYUSH (Ayurveda, Yoga, Unani, Siddha, Homeopathy) and modern medicine.

User query: "{message}"

Please provide a response that includes:
1. A brief medical assessment (maximum 3-4 lines)
2. Traditional disease name (if applicable)
3. AYUSH system (Ayurveda/Unani/Siddha/Homeopathy/Yoga)
4. Relevant ICD-10 or ICD-11 code (if applicable)

Keep the main description to exactly 3-4 lines. Then add the traditional name, system, and ICD code as separate structured information.

Format your response as:
[Brief 3-4 line medical assessment]

Traditional Name: [name if applicable]
AYUSH System: [system if applicable]  
ICD Code: [code if applicable]

Important: Always include a disclaimer about consulting healthcare professionals."""
        
        # Generate response
        response = model.generate_content(prompt)
        print(f"Gemini response received: {response.text[:100]}...")
        
        return jsonify({
            "message": message,
            "response": response.text,
            "source": "Gemini AI"
        })
        
    except Exception as e:
        print(f"Gemini API error: {e}")
        print(f"Error type: {type(e)}")
        return jsonify({
            "error": "Failed to get response from Gemini AI",
            "fallback": "Please consult with a qualified healthcare professional for medical advice.",
            "debug": str(e)
        }), 500

@app.route('/search')
def search_mappings():
    """
    Search mappings by code, name, or keyword
    Query params: q (search query), system (optional filter)
    """
    search_query = request.args.get('q', '').strip()
    system_filter = request.args.get('system', '').strip()
    page = request.args.get('page', 1, type=int)
    per_page = 15
    offset = (page - 1) * per_page
    
    if not search_query:
        return jsonify({"error": "Search query parameter 'q' is required"}), 400
    
    # Search in multiple fields
    search_pattern = f"%{search_query}%"
    
    # Build where clause with optional system filter
    where_conditions = [
        "ayush_term LIKE %s",
        "modern_correlate LIKE %s", 
        "icd_10_code LIKE %s",
        "icd_11_code LIKE %s"
    ]
    count_params = [search_pattern, search_pattern, search_pattern, search_pattern]
    
    if system_filter:
        where_conditions.append("ayush_system = %s")
        count_params.append(system_filter)
    
    where_clause = "WHERE (" + " OR ".join(where_conditions[:-1] if system_filter else where_conditions) + ")"
    if system_filter:
        where_clause += f" AND {where_conditions[-1]}"
    
    # Count query for pagination (adapted to ayush_icd_mappings schema)
    count_query = f"SELECT COUNT(*) as total FROM ayush_icd_mappings {where_clause}"
    
    count_params = tuple(count_params)
    count_result = execute_query(count_query, count_params, fetch_one=True)
    
    if not count_result.get("success"):
        return jsonify({"error": "Failed to get search count"}), 500
    
    total_records = count_result["data"]["total"] if count_result["data"] else 0
    total_pages = math.ceil(total_records / per_page)
    
    # Main search query (adapted to ayush_icd_mappings schema)
    search_sql = f"""
        SELECT id, ayush_term, ayush_system, modern_correlate, icd_10_code, icd_11_code
        FROM ayush_icd_mappings
        {where_clause}
        ORDER BY 
            CASE 
                WHEN ayush_term = %s THEN 1
                WHEN icd_11_code = %s THEN 2
                WHEN ayush_term LIKE %s THEN 3
                WHEN modern_correlate LIKE %s THEN 4
                ELSE 5
            END,
            ayush_term
        LIMIT %s OFFSET %s
    """
    
    search_params = count_params + (
        search_query, search_query, f"{search_query}%", f"{search_query}%",
        per_page, offset
    )
    
    result = execute_query(search_sql, search_params)
    
    if not result.get("success"):
        return jsonify({"error": result.get("error", "Search failed")}), 500
    
    return jsonify({
        "data": result["data"] or [],
        "search_query": search_query,
        "pagination": {
            "current_page": page,
            "per_page": per_page,
            "total_records": total_records,
            "total_pages": total_pages,
            "has_next": page < total_pages,
            "has_prev": page > 1
        },
        "filter": {
            "system": system_filter or None
        }
    })

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    # Check database connection on startup
    connection = get_db_connection()
    if connection:
        print("✅ Database connection successful")
        connection.close()
    else:
        print("❌ Database connection failed - check your configuration")
    
    # Run the Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)
