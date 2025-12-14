# 🏛️ NPM Sofia - National Polytechnic Museum

**Educational Project for the National Polytechnic Museum in Sofia, Bulgaria**

This is a modern digital companion application for museum visitors, featuring interactive exhibits exploration, QR code scanning, and visitor recommendations based on shared interests.

## 📋 What You Have

✅ **Backend**: Django REST API with authentication, exhibits, favorites, and recommendations  
✅ **Frontend**: Beautiful modern web interface with camera QR scanning  
✅ **CORS**: Already configured for local development  
✅ **Test Data**: Bulgarian polytechnic museum exhibits (computers, vehicles, communications)  
✅ **Smart Recommendations**: Weighted Cosine Similarity algorithm  

## 🚀 Quick Start (3 Steps)

### Step 1: Start the Backend

Open a terminal and run:

```bash
cd /home/yuriy/marketing-project
source venv/bin/activate
python manage.py migrate
python manage.py populate_exhibits  # Optional: Add test data
python manage.py runserver
```

The backend will run at: `http://127.0.0.1:8000`

### Step 2: Start the Frontend

Open a **NEW** terminal and run:

```bash
cd /home/yuriy/marketing-project/frontend
python -m http.server 8080
```

The frontend will run at: `http://127.0.0.1:8080`

### Step 3: Open Your Browser

Navigate to: **http://127.0.0.1:8080**

## 🎯 First Time Use

1. **Register an Account**
   - Click "Register here"
   - Fill in your details (name, field of work, age, city)
   - Save your token!

2. **Explore Exhibits**
   - Browse the gallery
   - Click hearts to favorite exhibits

3. **Find Similar Visitors**
   - Go to "Recommendations"
   - See people who like similar exhibits

4. **Scan QR Codes**
   - Click "Scan QR Code" button
   - Enter QR code from exhibit
   - Add to favorites instantly

## 📱 Features

### 🏛️ Exhibits Page
- View all museum exhibits
- Beautiful card layout with images
- Section categories
- One-click favorites

### ❤️ My Favorites
- All your favorited exhibits
- Quick access to saved items
- Remove from favorites

### 👥 Recommendations
- Find visitors with similar interests
- Similarity scoring system:
  - Same exhibit: 10 points
  - Same section: 3 points

### 👤 Profile
- View your account info
- Access token for future logins
- Member since date

## 🛠️ Admin Tasks

### Add More Exhibits

Edit `exhibits/management/commands/populate_exhibits.py` and run:

```bash
python manage.py populate_exhibits
```

### Reset Database

```bash
python manage.py flush
python manage.py migrate
python manage.py populate_exhibits
```

### Create Admin User

```bash
python manage.py createsuperuser
```

Access admin at: `http://127.0.0.1:8000/admin`

## 📊 API Endpoints

All endpoints are at: `http://127.0.0.1:8000/api/`

### Authentication
- `POST /profiles/` - Register new user
- `GET /profiles/1/` - Get profile (requires token)

### Exhibits
- `GET /exhibits/` - List all exhibits
- `GET /exhibits/1/` - Get favorites
- `POST /exhibits/favorite/` - Add to favorites

### Recommendations
- `GET /profiles/similar_profiles/` - Get similar users

## 🎨 Customization

### Change Colors

Edit `frontend/css/styles.css`:

```css
:root {
    --primary-color: #6366f1;    /* Change to your color */
    --secondary-color: #8b5cf6;  /* Change to your color */
}
```

### Change Backend URL

Edit `frontend/js/config.js`:

```javascript
const CONFIG = {
    API_BASE_URL: 'http://your-backend-url/api',
};
```

## 🐛 Troubleshooting

### Backend won't start
- Make sure you activated the virtual environment: `source venv/bin/activate`
- Run migrations: `python manage.py migrate`

### Frontend can't connect
- Check backend is running on port 8000
- Check CORS is enabled in `settings.py`
- Open browser console (F12) to see errors

### No exhibits showing
- Run: `python manage.py populate_exhibits`

### CORS errors
- Make sure `corsheaders` is in `INSTALLED_APPS`
- Check `CORS_ALLOWED_ORIGINS` in `settings.py`

## 📁 Project Structure

```
marketing-project/
├── frontend/               # Frontend application
│   ├── index.html         # Main HTML file
│   ├── css/
│   │   └── styles.css     # All styles
│   ├── js/
│   │   ├── config.js      # Configuration
│   │   ├── api.js         # API service
│   │   ├── auth.js        # Authentication
│   │   └── app.js         # Main app logic
│   └── README.md          # Frontend docs
├── marketingbackend/      # Django settings
├── profiles/              # User profiles app
├── exhibits/              # Exhibits app
│   └── management/
│       └── commands/
│           └── populate_exhibits.py
└── manage.py              # Django management
```

## 🏫 About This Educational Project

### National Polytechnic Museum, Sofia
Located in Sofia, Bulgaria, the National Polytechnic Museum showcases:
- 🖥️ Bulgarian computing history (ELKA, Pravetz computers)
- ⚡ Energy and power systems
- 🚗 Transportation heritage
- 📡 Communications technology

### Project Features
- **QR Code Scanning**: Visitors can scan exhibit QR codes with their phone camera
- **Personal Collections**: Build your favorite exhibits collection
- **Smart Recommendations**: Find visitors with similar interests using ML algorithms
- **Modern UI**: Beautiful, responsive design that works on all devices

## 🎓 Learning Resources

- **Django REST Framework**: https://www.django-rest-framework.org/
- **Modern CSS**: https://web.dev/learn/css/
- **JavaScript ES6+**: https://javascript.info/
- **Machine Learning**: Weighted Cosine Similarity for recommendations

## 💡 Educational Use

This project demonstrates:
1. ✅ Full-stack web development (Django + JavaScript)
2. ✅ RESTful API design
3. ✅ Machine learning in recommendations
4. ✅ Modern frontend techniques (SPA, Camera API)
5. ✅ User authentication and permissions

## 🤝 Need Help?

- Check the console logs (F12 in browser)
- Review `frontend/README.md` for detailed frontend docs
- Check Django documentation for backend issues

---

**🇧🇬 Made for the National Polytechnic Museum, Sofia, Bulgaria**



