from app import app
from models import db, Admin, BlogPost
from datetime import datetime
from dotenv import load_dotenv
import os
load_dotenv()

def init_database():
    with app.app_context():
        db.create_all()
        
        existing_admin = Admin.query.filter_by(username='admin').first()
        if not existing_admin:
            admin = Admin(
                os.getenv('ADMIN_USERNAME', 'admin'),
                email=os.getenv('ADMIN_EMAIL', 'admin@example.com')
            )
            admin.set_password(os.getenv('ADMIN_PASSWORD', 'admin123'))
            db.session.add(admin)
            print("Created admin user (username: admin, password: admin123)")
        
        if BlogPost.query.count() == 0:
            sample_posts = [
                {
                    'title': 'The Future of Artificial Intelligence in 2025',
                    'slug': 'future-of-artificial-intelligence-2025',
                    'content': '''# The Future of Artificial Intelligence in 2025

Artificial Intelligence continues to evolve at an unprecedented pace. As we move through 2025, we're witnessing remarkable breakthroughs that are reshaping how we live and work.

## Key Developments

### 1. Enhanced Natural Language Processing
The latest language models have achieved near-human levels of understanding and generation, making AI assistants more helpful and intuitive than ever before.

### 2. AI in Healthcare
Machine learning algorithms are now capable of detecting diseases earlier and with greater accuracy, potentially saving millions of lives.

### 3. Autonomous Systems
From self-driving cars to automated manufacturing, AI-powered autonomous systems are becoming increasingly sophisticated and reliable.

## The Impact on Society

The integration of AI into our daily lives brings both opportunities and challenges. We must ensure that AI development remains ethical, transparent, and beneficial to all of humanity.

> "The development of full artificial intelligence could spell the end of the human race... or the beginning of a new era of prosperity."

## Looking Ahead

As we continue to push the boundaries of what's possible with AI, it's crucial to maintain a balance between innovation and responsibility. The future is bright, but it requires careful stewardship.

**What are your thoughts on the future of AI? Share your perspectives in the comments below!**''',
                    'excerpt': 'Explore the latest developments in artificial intelligence and how they are shaping our future in 2025.',
                    'image_url': 'https://images.unsplash.com/photo-1677442136019-21780ecad995?w=800&h=500&fit=crop',
                    'category': 'AI',
                    'author': 'Alqudimi Technology',
                    'published': True
                },
                {
                    'title': 'Modern Web Development: Best Practices for 2025',
                    'slug': 'modern-web-development-best-practices-2025',
                    'content': '''# Modern Web Development: Best Practices for 2025

The web development landscape is constantly evolving. Here are the best practices that every developer should follow in 2025.

## Performance Optimization

- **Code Splitting**: Break your JavaScript into smaller chunks
- **Lazy Loading**: Load images and components only when needed
- **CDN Usage**: Distribute static assets globally for faster access

## Security First

Security should never be an afterthought. Implement:

1. HTTPS everywhere
2. Content Security Policy (CSP)
3. Regular dependency updates
4. Input validation and sanitization

## Responsive Design

With the variety of devices available today, responsive design is non-negotiable. Use:

- CSS Grid and Flexbox for layouts
- Mobile-first approach
- Adaptive images and media queries

## Accessibility Matters

Make your websites accessible to everyone:

- Semantic HTML
- ARIA labels where necessary
- Keyboard navigation support
- Sufficient color contrast

## Conclusion

Following these best practices will help you build faster, more secure, and more accessible websites that provide excellent user experiences.''',
                    'excerpt': 'Learn the essential best practices for modern web development in 2025, from performance optimization to accessibility.',
                    'image_url': 'https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=800&h=500&fit=crop',
                    'category': 'Development',
                    'author': 'Alqudimi Technology',
                    'published': True
                },
                {
                    'title': 'Cloud Computing Trends Shaping the Industry',
                    'slug': 'cloud-computing-trends-shaping-industry',
                    'content': '''# Cloud Computing Trends Shaping the Industry

Cloud computing has revolutionized how businesses operate. Let's explore the trends that are defining the industry today.

## Multi-Cloud Strategies

Organizations are increasingly adopting multi-cloud approaches to:

- Avoid vendor lock-in
- Optimize costs
- Improve reliability and redundancy

## Edge Computing

Edge computing is bringing computation closer to data sources, enabling:

- Reduced latency
- Better bandwidth utilization
- Enhanced privacy and security

## Serverless Architecture

Serverless computing continues to gain traction, offering:

- Pay-per-use pricing
- Automatic scaling
- Reduced operational overhead

## Kubernetes and Containerization

Container orchestration has become essential for:

- Application portability
- Efficient resource utilization
- Simplified deployment processes

## The Future

The cloud industry shows no signs of slowing down. As technologies mature and new innovations emerge, we can expect even more transformative changes ahead.''',
                    'excerpt': 'Discover the latest cloud computing trends that are transforming how businesses build and deploy applications.',
                    'image_url': 'https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=800&h=500&fit=crop',
                    'category': 'Technology',
                    'author': 'Alqudimi Technology',
                    'published': True
                },
                {
                    'title': 'Cybersecurity in the Age of Remote Work',
                    'slug': 'cybersecurity-age-remote-work',
                    'content': '''# Cybersecurity in the Age of Remote Work

The shift to remote work has introduced new cybersecurity challenges. Here's how to stay protected.

## Key Security Measures

### 1. VPN Usage
Always use a virtual private network when accessing company resources remotely.

### 2. Multi-Factor Authentication
Implement MFA across all critical systems and applications.

### 3. Endpoint Security
Ensure all devices have up-to-date antivirus and security software.

## Employee Training

The human element remains the weakest link in cybersecurity. Regular training should cover:

- Phishing awareness
- Password management
- Safe browsing practices
- Data handling procedures

## Zero Trust Architecture

Adopt a zero trust approach where:

- Every access request is verified
- Least privilege access is enforced
- Continuous monitoring is implemented

## Conclusion

Remote work is here to stay, and so are the security challenges it brings. By implementing robust security measures and fostering a security-aware culture, organizations can protect their assets while enabling flexible work arrangements.''',
                    'excerpt': 'Essential cybersecurity strategies for protecting your organization in the era of remote and hybrid work.',
                    'image_url': 'https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=800&h=500&fit=crop',
                    'category': 'Technology',
                    'author': 'Alqudimi Technology',
                    'published': True
                },
                {
                    'title': 'Getting Started with Machine Learning',
                    'slug': 'getting-started-machine-learning',
                    'content': '''# Getting Started with Machine Learning

Machine learning might seem daunting, but getting started is easier than you think. This guide will help you take your first steps.

## What is Machine Learning?

Machine learning is a subset of AI that enables systems to learn and improve from experience without being explicitly programmed.

## Prerequisites

Before diving in, you should have:

- Basic programming knowledge (Python recommended)
- Understanding of statistics and linear algebra
- Curiosity and patience!

## Your First ML Project

### Step 1: Choose a Simple Dataset
Start with beginner-friendly datasets like:
- Iris flowers classification
- MNIST handwritten digits
- Housing price prediction

### Step 2: Explore the Data
Use libraries like Pandas and Matplotlib to:
- Load and inspect data
- Visualize patterns
- Identify correlations

### Step 3: Build a Simple Model
Start with basic algorithms:
- Linear regression
- Decision trees
- K-nearest neighbors

### Step 4: Evaluate and Iterate
Measure your model's performance and refine it.

## Recommended Resources

- Scikit-learn documentation
- Kaggle tutorials and competitions
- Andrew Ng's Machine Learning course

## Conclusion

The journey into machine learning is exciting and rewarding. Start small, practice consistently, and don't be afraid to experiment!''',
                    'excerpt': 'A beginner-friendly guide to starting your journey in machine learning, complete with practical steps and resources.',
                    'image_url': 'https://images.unsplash.com/photo-1555255707-c07966088b7b?w=800&h=500&fit=crop',
                    'category': 'AI',
                    'author': 'Alqudimi Technology',
                    'published': True
                },
                {
                    'title': 'The Rise of Low-Code Development Platforms',
                    'slug': 'rise-of-low-code-development-platforms',
                    'content': '''# The Rise of Low-Code Development Platforms

Low-code and no-code platforms are democratizing software development. Let's explore this transformative trend.

## What are Low-Code Platforms?

Low-code platforms enable developers to build applications using visual interfaces and minimal hand-coding.

## Benefits

### 1. Faster Development
Build applications in days instead of months.

### 2. Lower Costs
Reduce development expenses and resource requirements.

### 3. Citizen Developers
Empower non-technical users to create solutions.

### 4. Agility
Quickly adapt to changing business requirements.

## Use Cases

Low-code platforms excel at:

- Business process automation
- Internal tools and dashboards
- Mobile app development
- Web applications

## Limitations

Despite their benefits, low-code platforms have constraints:

- Limited customization for complex requirements
- Potential vendor lock-in
- Performance considerations for high-scale applications

## The Future

Low-code development will continue to grow, but it won't replace traditional coding entirely. Instead, it will complement professional development, enabling faster delivery and broader participation in software creation.

## Getting Started

Popular low-code platforms to explore:
- Microsoft Power Apps
- OutSystems
- Mendix
- Bubble

Start with a simple project and experience the power of low-code development!''',
                    'excerpt': 'Explore how low-code development platforms are changing the software development landscape and enabling faster application delivery.',
                    'image_url': 'https://images.unsplash.com/photo-1517694712202-14dd9538aa97?w=800&h=500&fit=crop',
                    'category': 'Development',
                    'author': 'Alqudimi Technology',
                    'published': True
                }
            ]
            
            for post_data in sample_posts:
                post = BlogPost(**post_data)
                db.session.add(post)
            
            print(f"Created {len(sample_posts)} sample blog posts")
        
        db.session.commit()
        print("Database initialized successfully!")

if __name__ == '__main__':
    init_database()
