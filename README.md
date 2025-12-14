# 🏛️ National Polytechnic Museum Digital Companion

**Educational Web Application Project**  
*For the National Polytechnic Museum, Sofia, Bulgaria*

![Technology](https://img.shields.io/badge/Django-6.0-green)
![REST](https://img.shields.io/badge/DRF-3.16-blue)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-yellow)
![License](https://img.shields.io/badge/License-Educational-red)

## 📖 About

This is an educational full-stack web application designed as a digital companion for visitors of the National Polytechnic Museum in Sofia, Bulgaria. The application allows visitors to:

- 📱 **Scan QR codes** on exhibits using their phone camera
- ❤️ **Save favorite exhibits** to their personal collection  
- 👥 **Discover like-minded visitors** through smart recommendations
- 🎨 **Explore museum collections** with a modern, beautiful interface

## 🏛️ National Polytechnic Museum

The National Polytechnic Museum in Sofia showcases Bulgaria's rich technological heritage:

- **Computing & Technology**: ELKA and Pravetz computers - Bulgarian contributions to IT history
- **Energy & Power**: Historic generators, motors, and power systems
- **Transportation**: Vintage trams, Balkan cars, and railway equipment  
- **Communications**: Telegraph, radio, and broadcasting equipment

## 🎯 Educational Goals

This project demonstrates modern web development techniques:

### Backend (Django + DRF)
- RESTful API design
- Token-based authentication
- Database modeling and ORM
- Custom management commands
- CORS configuration

### Frontend (Vanilla JavaScript)
- Single Page Application (SPA)
- Camera API for QR scanning
- Async/await patterns
- Modern CSS (Grid, Flexbox, Animations)
- LocalStorage for persistence

### Algorithms
- **Weighted Cosine Similarity** for user recommendations
- **IDF (Inverse Document Frequency)** weighting
- Vector-based similarity calculations

## 🚀 Quick Start

### Prerequisites
- Python 3.13+
- Virtual environment
- Modern web browser with camera support

### Installation

```bash
# Clone repository
cd /home/yuriy/marketing-project

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Setup database
python manage.py migrate

# Populate test data
python manage.py populate_exhibits
python manage.py populate_users

# Run development server
python manage.py runserver
```

### Frontend

```bash
# In a new terminal
cd frontend
python -m http.server 8080
```

Open browser: `http://127.0.0.1:8080`

## 📁 Project Structure

```
marketing-project/
├── marketingbackend/       # Django settings & configuration
├── profiles/               # User profiles & authentication
│   ├── models.py          # Profile, ProfileToken models
│   ├── views.py           # Profile API endpoints
│   ├── auth.py            # Custom authentication
│   └── management/        # populate_users command
├── exhibits/              # Museum exhibits management
│   ├── models.py          # Exhibit, ExhibitSection, UserExhibit
│   ├── views.py           # Exhibits API endpoints  
│   └── management/        # populate_exhibits command
├── frontend/              # Single Page Application
│   ├── index.html         # Main HTML file
│   ├── css/
│   │   └── styles.css     # Modern responsive styles
│   ├── js/
│   │   ├── config.js      # API configuration
│   │   ├── api.js         # API service layer
│   │   ├── auth.js        # Authentication manager
│   │   ├── qr-scanner.js  # QR code camera scanning
│   │   └── app.js         # Main application logic
│   └── README.md          # Frontend documentation
└── requirements.txt       # Python dependencies
```

## ✨ Key Features

### 🎯 For Visitors

1. **Exhibit Discovery**
   - Browse all museum exhibits
   - Beautiful card-based layout
   - Section categorization

2. **QR Code Scanning**
   - Scan exhibit QR codes with phone camera
   - Auto-add to favorites
   - Manual code entry fallback

3. **Personal Collection**
   - Save favorite exhibits
   - Visual indicators (red hearts)
   - Persistent across sessions

4. **Smart Recommendations**
   - Find visitors with similar interests
   - ML-powered matching algorithm
   - Percentage-based similarity scores

### 🔧 For Developers

1. **Modern Stack**
   - Django 6.0 + REST Framework
   - Vanilla JavaScript (no frameworks)
   - CSS3 with modern features

2. **Best Practices**
   - RESTful API design
   - Token authentication
   - CORS configuration
   - Responsive design

3. **Algorithms**
   - Weighted Cosine Similarity
   - Rarity-based weighting
   - Vector similarity calculations

## 🎨 Screenshots

### Home Page
Modern landing page with authentication

### Exhibits Gallery  
Grid layout with all museum exhibits

### QR Scanner
Camera-based QR code scanning with live preview

### Recommendations
AI-powered visitor matching with similarity scores

## 📚 API Documentation

### Authentication
```http
POST /api/profiles/
Content-Type: application/json

{
  "name": "John Doe",
  "field_of_work": "Engineer",
  "age": 30,
  "city": "Sofia"
}

Response: { "token": "abc123..." }
```

### Exhibits
```http
GET /api/exhibits/
Authorization: Token abc123...

Response: [{ "id": 1, "title": "ELKA Computer", ... }]
```

### Favorites
```http
POST /api/exhibits/favorite/
Authorization: Token abc123...
Content-Type: application/json

{ "qr_code_id": "uuid-here" }
```

### Recommendations
```http
GET /api/profiles/similar_profiles/
Authorization: Token abc123...

Response: {
  "count": 5,
  "similar_profiles": [
    {
      "profile": { "name": "...", ... },
      "similarity_score": 35,
      "similarity_percentage": 87.5
    }
  ]
}
```

## 🧮 Recommendation Algorithm

The application uses **Weighted Cosine Similarity** to find similar visitors:

1. **Vector Representation**: Each user represented as vector of exhibit preferences
2. **Weighting**: Rare exhibits get higher weight (IDF-like)  
3. **Cosine Similarity**: Calculate angle between preference vectors
4. **Normalization**: Convert to 0-100% similarity score

```python
weight(exhibit) = log((total_users + 1) / (users_who_favorited + 1)) + 1
similarity = dot_product / (||user_A|| × ||user_B||)
percentage = similarity × 100
```

## 🌐 Technologies Used

**Backend:**
- Django 6.0
- Django REST Framework 3.16
- SQLite database
- django-cors-headers

**Frontend:**
- Vanilla JavaScript (ES6+)
- HTML5 (Camera API)
- CSS3 (Grid, Flexbox, Animations)
- html5-qrcode library
- Font Awesome icons

**Algorithms:**
- Cosine Similarity
- TF-IDF weighting
- Vector mathematics

## 📝 License

This is an educational project created for learning purposes.

## 🇧🇬 About Bulgaria's Tech Heritage

Bulgaria has a rich history in technology and computing:

- **ELKA**: First Bulgarian personal computer (1980s)
- **Pravetz**: Bulgarian Apple II-compatible computers
- **Software Industry**: Strong tradition in software development
- **Polytechnic Museum**: Preserving technological heritage since 1957

## 🤝 Contributing

This is an educational project. Suggestions and improvements are welcome!

## 📧 Contact

Project created as an educational demonstration of modern web development practices.

---

**🏛️ National Polytechnic Museum, Sofia, Bulgaria**  
*Preserving Bulgaria's Technological Heritage*

