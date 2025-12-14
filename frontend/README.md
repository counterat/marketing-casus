# Museum Explorer Frontend

A beautiful, modern single-page application for exploring museum exhibits and connecting with visitors who share similar interests.

## Features

✨ **Modern Design**: Beautiful gradient backgrounds, smooth animations, and responsive layout  
🏛️ **Exhibit Gallery**: Browse all available museum exhibits  
❤️ **Favorites**: Save your favorite exhibits with QR code scanning  
👥 **Recommendations**: Discover visitors with similar interests  
📱 **Responsive**: Works perfectly on desktop, tablet, and mobile devices  
🎨 **No Dependencies**: Pure vanilla JavaScript, no frameworks required  

## Getting Started

### 1. Configure Backend URL

Edit `js/config.js` and set your backend URL:

```javascript
const CONFIG = {
    API_BASE_URL: 'http://127.0.0.1:8000/api',
    // ...
};
```

### 2. Enable CORS on Backend

Make sure your Django backend has CORS enabled. Install django-cors-headers:

```bash
pip install django-cors-headers
```

Add to `settings.py`:

```python
INSTALLED_APPS = [
    # ...
    'corsheaders',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    # ... other middleware
]

CORS_ALLOWED_ORIGINS = [
    "http://localhost:8000",
    "http://127.0.0.1:8000",
    "http://localhost:3000",
]
```

### 3. Serve the Frontend

You can use any static file server. For example:

**Python:**
```bash
cd frontend
python -m http.server 8080
```

**Node.js:**
```bash
cd frontend
npx http-server -p 8080
```

**VS Code Live Server:**
- Install "Live Server" extension
- Right-click on `index.html` and select "Open with Live Server"

### 4. Open in Browser

Navigate to `http://localhost:8080` (or your configured port)

## Usage

### First Time User

1. Click "Register here" on the login page
2. Fill in your profile information:
   - Full Name
   - Field of Work
   - Age
   - City
3. Save your access token (displayed after registration)
4. You'll be automatically logged in

### Returning User

1. Enter your access token on the login page
2. Click "Login"

### Exploring Exhibits

- Browse all exhibits in the "Exhibits" tab
- Click the heart icon to add exhibits to favorites
- Use "Scan QR Code" button to add exhibits by QR code

### Finding Similar Visitors

- Go to "Recommendations" tab
- See visitors who favorited similar exhibits
- Similarity score shows how closely your interests match

### Managing Profile

- View your profile details in the "Profile" tab
- Your access token is displayed for future logins

## Pages

### 🏛️ Exhibits
Browse all available museum exhibits with beautiful cards showing:
- Exhibit image/icon
- Section category
- Title and description
- QR code reference
- Favorite button

### ❤️ My Favorites
View all exhibits you've favorited. Empty state shown when no favorites exist.

### 👥 Recommendations
Discover visitors with similar interests based on:
- **Exact matches**: Same exhibits (10 points)
- **Section matches**: Same category (3 points)

### 👤 Profile
View your account information:
- Name, field of work, age, city
- Member since date
- Access token for future logins

## Design Features

- **Gradient Backgrounds**: Beautiful purple gradients throughout
- **Smooth Animations**: Fade-in, slide-up, and hover effects
- **Card-Based Layout**: Clean, modern card designs
- **Responsive Grid**: Automatically adjusts to screen size
- **Toast Notifications**: Success/error messages
- **Loading States**: Spinner for async operations
- **Modal Dialogs**: QR code scanner modal
- **Mobile Menu**: Hamburger menu for small screens

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Tech Stack

- **HTML5**: Semantic markup
- **CSS3**: Modern features (Grid, Flexbox, Animations)
- **Vanilla JavaScript**: ES6+ features
- **Font Awesome**: Icons
- **No build process**: Ready to use!

## API Endpoints Used

- `POST /api/profiles/` - Register new user
- `GET /api/profiles/1/` - Get user profile
- `GET /api/exhibits/` - List all exhibits
- `GET /api/exhibits/1/` - Get user's favorite exhibits
- `POST /api/exhibits/favorite/` - Add exhibit to favorites
- `GET /api/profiles/similar_profiles/` - Get similar users

## Customization

### Colors

Edit CSS variables in `css/styles.css`:

```css
:root {
    --primary-color: #6366f1;
    --secondary-color: #8b5cf6;
    --accent-color: #ec4899;
    /* ... more colors */
}
```

### Layout

Modify grid layouts:

```css
.exhibits-grid {
    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
    gap: 32px;
}
```

## Troubleshooting

### CORS Errors

Make sure django-cors-headers is properly configured on the backend.

### API Not Responding

Check that:
1. Backend server is running on correct port
2. `API_BASE_URL` in config.js matches your backend URL
3. No firewall blocking connections

### Authentication Issues

- Make sure you're using the correct token
- Token is saved in localStorage
- Check browser console for errors

## License

MIT License - Feel free to use and modify!



