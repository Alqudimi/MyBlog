import os
from flask import Flask, render_template, request, redirect, url_for, flash, abort
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from flask_wtf.csrf import CSRFProtect
from models import db, Admin, BlogPost
from datetime import datetime
import markdown
import re

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SESSION_SECRET', 'dev-secret-key-change-in-production')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

csrf = CSRFProtect(app)
db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'admin_login'

@login_manager.user_loader
def load_user(user_id):
    return Admin.query.get(int(user_id))

def create_slug(title):
    slug = title.lower()
    slug = re.sub(r'[^a-z0-9\s-]', '', slug)
    slug = re.sub(r'\s+', '-', slug)
    return slug

@app.route('/')
def home():
    recent_posts = BlogPost.query.filter_by(published=True).order_by(BlogPost.created_at.desc()).limit(3).all()
    return render_template('home.html', recent_posts=recent_posts)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/blog')
def blog():
    page = request.args.get('page', 1, type=int)
    category = request.args.get('category', None)
    
    query = BlogPost.query.filter_by(published=True)
    if category:
        query = query.filter_by(category=category)
    
    posts = query.order_by(BlogPost.created_at.desc()).paginate(page=page, per_page=6, error_out=False)
    categories = db.session.query(BlogPost.category).distinct().all()
    
    return render_template('blog.html', posts=posts, categories=[c[0] for c in categories if c[0]], current_category=category)

@app.route('/post/<slug>')
def post(slug):
    post = BlogPost.query.filter_by(slug=slug, published=True).first_or_404()
    post.views += 1
    db.session.commit()
    
    post.content_html = markdown.markdown(post.content, extensions=['fenced_code', 'tables'])
    
    recent_posts = BlogPost.query.filter(BlogPost.id != post.id, BlogPost.published == True).order_by(BlogPost.created_at.desc()).limit(3).all()
    
    return render_template('post.html', post=post, recent_posts=recent_posts)

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if current_user.is_authenticated:
        return redirect(url_for('admin_dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        admin = Admin.query.filter_by(username=username).first()
        
        if admin and admin.check_password(password):
            login_user(admin)
            next_page = request.args.get('next')
            return redirect(next_page or url_for('admin_dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('admin/login.html')

@app.route('/admin/logout')
@login_required
def admin_logout():
    logout_user()
    flash('You have been logged out successfully', 'success')
    return redirect(url_for('home'))

@app.route('/admin/dashboard')
@login_required
def admin_dashboard():
    total_posts = BlogPost.query.count()
    published_posts = BlogPost.query.filter_by(published=True).count()
    total_views = db.session.query(db.func.sum(BlogPost.views)).scalar() or 0
    recent_posts = BlogPost.query.order_by(BlogPost.created_at.desc()).limit(5).all()
    
    return render_template('admin/dashboard.html', 
                         total_posts=total_posts,
                         published_posts=published_posts,
                         total_views=total_views,
                         recent_posts=recent_posts)

@app.route('/admin/posts')
@login_required
def admin_posts():
    posts = BlogPost.query.order_by(BlogPost.created_at.desc()).all()
    return render_template('admin/posts.html', posts=posts)

@app.route('/admin/post/new', methods=['GET', 'POST'])
@login_required
def admin_new_post():
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        excerpt = request.form.get('excerpt')
        image_url = request.form.get('image_url')
        category = request.form.get('category')
        published = request.form.get('published') == 'on'
        
        slug = create_slug(title)
        
        existing_post = BlogPost.query.filter_by(slug=slug).first()
        if existing_post:
            slug = f"{slug}-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}"
        
        post = BlogPost(
            title=title,
            slug=slug,
            content=content,
            excerpt=excerpt,
            image_url=image_url,
            category=category,
            published=published,
            author=current_user.username
        )
        
        db.session.add(post)
        db.session.commit()
        
        flash('Post created successfully!', 'success')
        return redirect(url_for('admin_posts'))
    
    return render_template('admin/post_form.html', post=None)

@app.route('/admin/post/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def admin_edit_post(id):
    post = BlogPost.query.get_or_404(id)
    
    if request.method == 'POST':
        post.title = request.form.get('title')
        post.content = request.form.get('content')
        post.excerpt = request.form.get('excerpt')
        post.image_url = request.form.get('image_url')
        post.category = request.form.get('category')
        post.published = request.form.get('published') == 'on'
        
        new_slug = create_slug(post.title)
        if new_slug != post.slug:
            existing_post = BlogPost.query.filter_by(slug=new_slug).first()
            if existing_post and existing_post.id != post.id:
                new_slug = f"{new_slug}-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}"
            post.slug = new_slug
        
        db.session.commit()
        
        flash('Post updated successfully!', 'success')
        return redirect(url_for('admin_posts'))
    
    return render_template('admin/post_form.html', post=post)

@app.route('/admin/post/delete/<int:id>', methods=['POST'])
@login_required
def admin_delete_post(id):
    post = BlogPost.query.get_or_404(id)
    db.session.delete(post)
    db.session.commit()
    
    flash('Post deleted successfully!', 'success')
    return redirect(url_for('admin_posts'))

@app.template_filter('markdown')
def markdown_filter(text):
    return markdown.markdown(text, extensions=['fenced_code', 'tables'])

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5000, debug=True)
