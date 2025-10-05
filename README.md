# NAMASTE/ICD-11 TM2 Mapping System

A comprehensive web application for integrating NAMASTE (traditional medicine codes) and ICD-11 Traditional Medicine Module 2 (TM2) mappings into Electronic Medical Record (EMR) systems, complying with EHR Standards for India.

## 🌟 Features

### Backend (Flask API)
- **RESTful API** with GET-only operations for security
- **MySQL Database Integration** with connection pooling
- **Paginated Results** (15 items per page)
- **Advanced Search** across multiple fields
- **Statistics Dashboard** with system counts
- **Error Handling** and logging
- **CORS Support** for cross-origin requests

### Frontend (HTML/CSS/JS)
- **Responsive Design** that works on all devices
- **Modern UI** with gradient backgrounds and smooth animations
- **Interactive Data Table** with click-to-view details
- **Real-time Search** with instant results
- **Modal Popups** for detailed mapping information
- **Statistics Cards** showing system overview

### Chatbot Integration
- **Medical Assistant** chatbot interface
- **Symptom Analysis** (placeholder for external API)
- **Collapsible Interface** to save screen space
- **Chat History** with user and bot messages
- **API Integration Ready** for external medical APIs

## 📁 Project Structure

```
FINAL SIH PROJECT/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── ayush_icd_mappings_full.sql    # Authoritative AYUSH→ICD dataset (use this)
├── .env.example          # Environment variables template
├── README.md             # This documentation
├── templates/
│   └── index.html        # Main HTML template
└── static/
    ├── css/
    │   └── style.css     # Stylesheet with modern design
    └── js/
        └── app.js        # Frontend JavaScript functionality
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- MySQL 5.7 or higher
- Modern web browser

### 1. Database Setup

```bash
# Login to MySQL
mysql -u root -p

# Create database and import AYUSH dataset (preferred)
source ayush_icd_mappings_full.sql
```

### 2. Environment Configuration

```bash
# Copy environment template
cp .env.example .env

# Edit .env file with your database credentials
nano .env
```

### 3. Python Environment Setup

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 4. Run the Application

```bash
# Start the Flask server
python app.py
```

The application will be available at: `http://localhost:5000`

## 🔧 API Endpoints

### Base URL: `http://localhost:5000`

| Endpoint | Method | Description | Parameters |
|----------|--------|-------------|------------|
| `/` | GET | Main application interface | - |
| `/api` | GET | API information | - |
| `/mappings` | GET | Get paginated mappings | `page` (optional) |
| `/mappings/<id>` | GET | Get specific mapping details | `id` (required) |
| `/counts` | GET | Get system statistics | - |
| `/search` | GET | Search mappings | `q` (required), `page` (optional) |

### Example API Calls

```bash
# Get first page of mappings
curl "http://localhost:5000/mappings?page=1"

# Search for specific terms
curl "http://localhost:5000/search?q=diabetes"

# Get mapping details
curl "http://localhost:5000/mappings/1"

# Get system statistics
curl "http://localhost:5000/counts"

## API Response Fields

The endpoints now return fields from `ayush_icd_mappings`:

- `GET /mappings` and `GET /search` items include: `id`, `ayush_term`, `ayush_system`, `modern_correlate`, `icd_10_code`, `icd_11_code`.
- `GET /mappings/<id>` returns the same fields for a single record.
- `GET /counts` returns rows of `{ ayush_system, count }` and a `total_mappings` integer.
```

## 🗄️ Database Schema

### Main Table: `ayush_icd_mappings`

| Column | Type | Description |
|--------|------|-------------|
| `id` | INT | Primary key |
| `ayush_term` | VARCHAR(255) | AYUSH disease/term |
| `ayush_system` | VARCHAR(50) | AYUSH system (Ayurveda, Unani, Siddha, etc.) |
| `modern_correlate` | VARCHAR(255) | Modern medical correlate/diagnosis |
| `icd_10_code` | VARCHAR(50) | ICD-10 code range/code |
| `icd_11_code` | VARCHAR(50) | ICD-11 code/range |

## 🎨 Frontend Features

### Statistics Dashboard
- **Total Mappings Count**
- **System-wise Breakdown** (by `ayush_system`: Ayurveda, Unani, Siddha, etc.)
- **Visual Cards** with icons and animations

### Search Functionality
- **Real-time Search** across all text fields
- **Highlighted Results** with relevance ranking
- **Search History** and clear functionality
- **Pagination** for search results

### Data Table
- **Sortable Columns** (planned feature)
- **Clickable Rows** for detailed view
- **Responsive Design** for mobile devices
- **Loading States** and error handling

### Modal Details
- **Complete Mapping Information**
- **Formatted Display** with labels
- **Close on Escape** key or overlay click
- **Smooth Animations**

## 🤖 Chatbot Integration

### Current Features
- **Symptom Input** text interface
- **Mock Responses** for demonstration
- **Chat History** preservation
- **Collapsible Interface**

### API Integration Setup
To connect with an external medical API:

1. **Update Environment Variables**:
   ```bash
   DISEASE_API_URL=https://your-medical-api.com/analyze
   DISEASE_API_KEY=your_api_key_here
   ```

2. **Modify JavaScript** in `static/js/app.js`:
   ```javascript
   // Replace the generateMockMedicalResponse function
   async function callMedicalAPI(symptoms) {
       const response = await fetch(process.env.DISEASE_API_URL, {
           method: 'POST',
           headers: {
               'Authorization': `Bearer ${process.env.DISEASE_API_KEY}`,
               'Content-Type': 'application/json'
           },
           body: JSON.stringify({ symptoms: symptoms })
       });
       return await response.json();
   }
   ```

## 🔒 Security Features

- **GET-only API** endpoints for data safety
- **SQL Injection Protection** using parameterized queries
- **CORS Configuration** for controlled access
- **Environment Variables** for sensitive data
- **Error Handling** without exposing system details

## 📱 Responsive Design

The application is fully responsive and works on:
- **Desktop** computers (1200px+)
- **Tablets** (768px - 1199px)
- **Mobile** devices (320px - 767px)

### Mobile Optimizations
- **Collapsible Navigation**
- **Touch-friendly Buttons**
- **Optimized Table Display**
- **Responsive Chatbot**

## 🧪 Testing

### Manual Testing Checklist
- [ ] Database connection successful
- [ ] All API endpoints respond correctly
- [ ] Pagination works properly
- [ ] Search functionality returns relevant results
- [ ] Modal opens and closes correctly
- [ ] Chatbot interface is functional
- [ ] Responsive design works on different screen sizes

### Sample Test Data
The database schema includes 15 sample mappings for testing:
- **NAMASTE codes** (NAM001-NAM008)
- **ICD-11 codes** (ICD001-ICD003)
- **TM2 codes** (TM001-TM002)
- **Hybrid mappings** (HYB001-HYB002)

## 🚀 Deployment

### Production Considerations
1. **Environment Variables**: Use production database credentials
2. **Debug Mode**: Set `app.run(debug=False)` in production
3. **HTTPS**: Configure SSL certificates
4. **Database**: Use connection pooling and optimize queries
5. **Caching**: Implement Redis for frequently accessed data
6. **Monitoring**: Add logging and health check endpoints

### Docker Deployment (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "app.py"]
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is developed for the Smart India Hackathon (SIH) and is intended for educational and healthcare improvement purposes.

## 🆘 Troubleshooting

### Common Issues

**Database Connection Failed**
- Check MySQL service is running
- Verify credentials in `.env` file
- Ensure database exists and is accessible

**API Endpoints Not Working**
- Confirm Flask server is running on port 5000
- Check for any Python errors in console
- Verify CORS settings if accessing from different domain

**Frontend Not Loading**
- Ensure all static files are in correct directories
- Check browser console for JavaScript errors
- Verify API_BASE_URL in app.js matches your server

**Chatbot Not Responding**
- Check if external API credentials are configured
- Verify network connectivity
- Review browser console for API call errors

## 📞 Support

For technical support or questions about this implementation, please refer to the documentation or create an issue in the project repository.

---

**Built with ❤️ for Smart India Hackathon 2024**
