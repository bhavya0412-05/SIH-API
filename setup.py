#!/usr/bin/env python3
"""
Setup script for NAMASTE/ICD-11 TM2 Mapping System
This script helps with initial configuration and database setup
"""

import os
import sys
import subprocess
import mysql.connector
from mysql.connector import Error

def print_header():
    """Print setup header"""
    print("=" * 60)
    print("🏥 NAMASTE/ICD-11 TM2 Mapping System Setup")
    print("=" * 60)
    print()

def check_python_version():
    """Check if Python version is compatible"""
    print("📋 Checking Python version...")
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        print(f"   Current version: {sys.version}")
        return False
    print(f"✅ Python {sys.version.split()[0]} detected")
    return True

def check_mysql():
    """Check if MySQL is available"""
    print("\n📋 Checking MySQL availability...")
    try:
        # Try to connect to MySQL
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='9694929159'  # Default empty password
        )
        if connection.is_connected():
            print("✅ MySQL server is accessible")
            connection.close()
            return True
    except Error as e:
        print(f"❌ MySQL connection failed: {e}")
        print("   Please ensure MySQL is installed and running")
        return False

def create_virtual_environment():
    """Create Python virtual environment"""
    print("\n📋 Setting up virtual environment...")
    
    if os.path.exists('venv'):
        print("✅ Virtual environment already exists")
        return True
    
    try:
        subprocess.run([sys.executable, '-m', 'venv', 'venv'], check=True)
        print("✅ Virtual environment created successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to create virtual environment: {e}")
        return False

def install_dependencies():
    """Install Python dependencies"""
    print("\n📋 Installing Python dependencies...")
    
    # Determine the correct pip path
    if os.name == 'nt':  # Windows
        pip_path = os.path.join('venv', 'Scripts', 'pip')
    else:  # Unix/Linux/macOS
        pip_path = os.path.join('venv', 'bin', 'pip')
    
    try:
        subprocess.run([pip_path, 'install', '-r', 'requirements.txt'], check=True)
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def create_env_file():
    """Create .env file from template"""
    print("\n📋 Creating environment configuration...")
    
    if os.path.exists('.env'):
        print("✅ .env file already exists")
        return True
    
    if not os.path.exists('.env.example'):
        print("❌ .env.example template not found")
        return False
    
    # Get database credentials from user
    print("\n🔧 Database Configuration:")
    db_host = input("Enter MySQL host (default: localhost): ").strip() or 'localhost'
    db_name = input("Enter database name (default: namaste_icd11): ").strip() or 'namaste_icd11'
    db_user = input("Enter MySQL username (default: root): ").strip() or 'root'
    db_password = input("Enter MySQL password: ").strip()
    db_port = input("Enter MySQL port (default: 3306): ").strip() or '3306'
    
    # Create .env file
    with open('.env.example', 'r') as template:
        content = template.read()
    
    content = content.replace('localhost', db_host)
    content = content.replace('namaste_icd11', db_name)
    content = content.replace('root', db_user)
    content = content.replace('your_password_here', db_password)
    content = content.replace('3306', db_port)
    
    with open('.env', 'w') as env_file:
        env_file.write(content)
    
    print("✅ .env file created successfully")
    return True

def setup_database():
    """Setup database and import schema"""
    print("\n📋 Setting up database...")
    
    # Load environment variables
    from dotenv import load_dotenv
    load_dotenv()
    
    db_config = {
        'host': os.getenv('DB_HOST', 'localhost'),
        'user': os.getenv('DB_USER', 'root'),
        'password': os.getenv('DB_PASSWORD', ''),
        'port': int(os.getenv('DB_PORT', 3306))
    }
    
    try:
        # Connect to MySQL server
        connection = mysql.connector.connect(**db_config)
        cursor = connection.cursor()
        
        # Create database
        db_name = os.getenv('DB_NAME', 'namaste_icd11')
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
        print(f"✅ Database '{db_name}' created/verified")
        
        # Use the database
        cursor.execute(f"USE {db_name}")
        
        # Read and execute SQL file (prefer ayush_icd_mappings_full.sql)
        sql_file = 'ayush_icd_mappings_full.sql' if os.path.exists('ayush_icd_mappings_full.sql') else 'database_schema.sql'

        if os.path.exists(sql_file):
            with open(sql_file, 'r') as schema_file:
                schema_content = schema_file.read()
            
            # Split and execute statements
            statements = schema_content.split(';')
            for statement in statements:
                statement = statement.strip()
                if statement and not statement.startswith('--'):
                    cursor.execute(statement)
            
            connection.commit()
            print(f"✅ SQL imported successfully from {sql_file}")
        else:
            print("❌ SQL file not found. Place 'ayush_icd_mappings_full.sql' in the project root.")
            return False
        
        cursor.close()
        connection.close()
        return True
        
    except Error as e:
        print(f"❌ Database setup failed: {e}")
        return False

def test_application():
    """Test if the application starts correctly"""
    print("\n📋 Testing application startup...")
    
    try:
        # Import the Flask app
        sys.path.append(os.getcwd())
        from app import app, get_db_connection
        
        # Test database connection
        connection = get_db_connection()
        if connection:
            print("✅ Database connection test passed")
            connection.close()
        else:
            print("❌ Database connection test failed")
            return False
        
        print("✅ Application setup test passed")
        return True
        
    except Exception as e:
        print(f"❌ Application test failed: {e}")
        return False

def print_next_steps():
    """Print next steps for the user"""
    print("\n" + "=" * 60)
    print("🎉 Setup completed successfully!")
    print("=" * 60)
    print("\n📝 Next Steps:")
    print("1. Activate the virtual environment:")
    if os.name == 'nt':  # Windows
        print("   venv\\Scripts\\activate")
    else:  # Unix/Linux/macOS
        print("   source venv/bin/activate")
    
    print("\n2. Start the Flask application:")
    print("   python app.py")
    
    print("\n3. Open your web browser and visit:")
    print("   http://localhost:5000")
    
    print("\n4. For API documentation, visit:")
    print("   http://localhost:5000/api")
    
    print("\n🔧 Configuration Files Created:")
    print("   • .env (database configuration)")
    print("   • venv/ (Python virtual environment)")
    
    print("\n📚 Documentation:")
    print("   • README.md (comprehensive guide)")
    print("   • database_schema.sql (database structure)")
    
    print("\n🆘 Need Help?")
    print("   • Check README.md for troubleshooting")
    print("   • Verify MySQL service is running")
    print("   • Ensure all dependencies are installed")
    print()

def main():
    """Main setup function"""
    print_header()
    
    # Check prerequisites
    if not check_python_version():
        return False
    
    if not check_mysql():
        return False
    
    # Setup steps
    steps = [
        ("Creating virtual environment", create_virtual_environment),
        ("Installing dependencies", install_dependencies),
        ("Creating environment configuration", create_env_file),
        ("Setting up database", setup_database),
        ("Testing application", test_application)
    ]
    
    for step_name, step_function in steps:
        print(f"\n🔄 {step_name}...")
        if not step_function():
            print(f"\n❌ Setup failed at: {step_name}")
            print("Please check the error messages above and try again.")
            return False
    
    print_next_steps()
    return True

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Setup interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error during setup: {e}")
        sys.exit(1)
