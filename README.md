# Alqudimi Technology Blog

A fully functional and modern personal blog website built with Flask (Python) for the backend and HTML, CSS, and JavaScript for the frontend.

## Features

### Frontend
- Modern, animated UI with tech company aesthetic
- Responsive design (desktop, tablet, mobile)
- CSS transitions, animations, and smooth effects
- Scroll-triggered animations and fade-ins
- Interactive hover effects
- SEO-friendly structure with meta tags

### Backend
- Flask web framework with MVC architecture
- SQLite database for posts and admin credentials
- Admin authentication system (password-protected, admin-only)
- Complete CRUD operations for blog posts
- Markdown support for rich text content
- Session management with Flask-Login

### Pages
- **Home**: Hero section, features, latest articles
- **About**: Company story, mission, values, expertise
- **Blog**: Article list with pagination and category filtering
- **Single Post**: Detailed article view with related posts
- **Contact**: Contact form and information
- **Admin Dashboard**: Analytics and post management

### Admin Features
- Secure login system
- Dashboard with statistics (total posts, views, etc.)
- Create, edit, and delete blog posts
- Publish/unpublish posts
- Markdown editor support
- Featured image URLs
- Category management

## Installation & Setup

1. The project dependencies are already installed via Replit

2. Initialize the database (already done):
```bash
python init_db.py
```

3. Run the application:
```bash
python app.py
```

The server will start on `http://0.0.0.0:5000`

## Default Admin Credentials

- **Username**: admin
- **Password**: admin123

**Important**: Change these credentials in production!

## Project Structure

```
.
├── app.py                 # Main Flask application
├── models.py             # Database models
├── init_db.py            # Database initialization script
├── templates/            # HTML templates
│   ├── base.html        # Base template
│   ├── home.html        # Home page
│   ├── about.html       # About page
│   ├── blog.html        # Blog list
│   ├── post.html        # Single post
│   ├── contact.html     # Contact page
│   └── admin/           # Admin templates
│       ├── login.html
│       ├── dashboard.html
│       ├── posts.html
│       └── post_form.html
├── static/              # Static files
│   ├── css/
│   │   └── style.css   # Main stylesheet
│   ├── js/
│   │   └── main.js     # JavaScript interactions
│   └── images/         # Image assets
└── blog.db             # SQLite database

```

## Technologies Used

- **Backend**: Flask, Flask-Login, Flask-SQLAlchemy, Werkzeug
- **Database**: SQLite
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Styling**: Custom CSS with animations
- **Icons**: Font Awesome
- **Fonts**: Google Fonts (Inter, Space Grotesk)

## Features in Detail

### Animations & Interactivity
- Smooth scroll behavior
- Fade-in animations on scroll
- Hover effects on cards and buttons
- Responsive navigation menu
- Flash messages with auto-dismiss
- Scroll-to-top button

### SEO & Accessibility
- Semantic HTML structure
- Meta tags for social sharing
- Alt text for images
- ARIA labels for buttons
- Keyboard navigation support
- Responsive design

### Security
- Password hashing with Werkzeug
- Session-based authentication with Flask-Login
- CSRF protection with Flask-WTF on all forms
- Admin-only access to dashboard with @login_required
- Secure cookie handling

## Customization

### Changing Colors
Edit the CSS variables in `static/css/style.css`:
```css
:root {
    --primary-color: #3b82f6;
    --secondary-color: #8b5cf6;
    /* ... */
}
```

### Adding Blog Posts
1. Login to admin dashboard at `/admin/login`
2. Click "New Post"
3. Fill in the form with title, content (Markdown supported), category, and image URL
4. Click "Create Post"

### Categories
Categories are created automatically when you assign them to posts. They appear in the blog filter menu.

## Admin Dashboard Routes

- `/admin/login` - Admin login
- `/admin/dashboard` - Main dashboard with statistics
- `/admin/posts` - Manage all posts
- `/admin/post/new` - Create new post
- `/admin/post/edit/<id>` - Edit existing post
- `/admin/logout` - Logout

## Production Deployment

For production deployment:

1. Change the admin password
2. Set a secure `SESSION_SECRET` environment variable
3. Use a production WSGI server (e.g., Gunicorn)
4. Consider using PostgreSQL instead of SQLite
5. Enable HTTPS
6. Set `debug=False` in `app.py`

