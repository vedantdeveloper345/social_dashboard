 Social Media Dashboard (Django Project)

A responsive, beginner-friendly Django web app that integrates mock social media feeds (Twitter, Instagram, and Facebook) and allows users to register, log in, edit profiles, and view engagement analytics — all within a clean, Bootstrap-powered dashboard.

 Features

 User Authentication — Register, Login, and Logout

 Profile Management — Edit bio, location, and social links

 Twitter Feed Simulation — Tweets with likes and retweets

 Instagram Feed Simulation — Posts with captions and likes

 Facebook Feed Simulation — Posts with comments and likes

 Analytics Section — Total likes, engagement, and post count

 Modern UI — Built using Bootstrap 5 and Bootstrap Icons

 Responsive Design — Works smoothly across desktop and mobile

 Modular Django Structure — Clean separation of views, models, and templates

 Tech Stack
Layer	Technology
Frontend	HTML, CSS, Bootstrap 5, Bootstrap Icons
Backend	Django 5.2 (Python 3.11)
Database	SQLite (default Django DB)
Authentication	Django’s built-in User model
Hosting	Local (can be deployed to Render/Heroku later)
 Installation & Setup
1️ Clone the Repository
git clone https://github.com/vedantdeveloper345/social_dashboard.git
cd social_dashboard

2️ Create Virtual Environment
python -m venv venv
venv\Scripts\activate   # On Windows

3️ Install Dependencies
pip install -r requirements.txt

4️ Apply Migrations
python manage.py migrate

5️ Run the Server
python manage.py runserver


Then open your browser and go to:
 http://127.0.0.1:8000/

 Mock API Explanation

This project uses mock data structures to simulate social media APIs — focusing on Django logic, authentication, and UI without requiring real API keys.

Each feed (Twitter, Instagram, Facebook) uses predefined JSON-like lists:

twitter_feed = [
    {"username": "elonmusk", "tweet": "Starship just launched! 🚀", "likes": 12000, "retweets": 2300},
]


 These can easily be replaced later with real API data using Python’s requests library or third-party integrations like tweepy.

 Author

Vedant Singh
