PhotoShare

PhotoShare is a small photo-sharing web app built with Django. Users can create an account, post pictures with an optional caption, and look at what other people have shared. I built it as a practice project to apply what I learned about Django: models, forms, views, templates, user accounts and file uploads.

Features
Accounts: register, log in and log out. The email address is used as the username.
Login required: every page except login and register sends logged-out visitors to the login page.
Posts: upload a picture (JPEG or PNG, up to 5 MB) with an optional caption.
Feed: all posts, newest first.
Profiles: open any user's profile to see their posts.
Post page: each post has its own page, with comments underneath.
Comments: logged-in users can comment on a post.
Delete: only the author of a post can delete it. Deleting a post also removes its picture file.
Likes: like or unlike a post with the star button.
Bookmarks: save posts and see them on a private Saved page.
Follow / unfollow: follow other users and see follower and following counts on their profile.
Built with
Python and Django
SQLite (Django's default database)
Pillow, for handling uploaded images
Bootstrap 5 and Bootstrap Icons (loaded from a CDN, so an internet connection is needed to see the styling)
A small custom CSS file for the pink-to-purple look
Getting started

You need Python installed.

Clone the repository and go into the folder:
git clone <repository-url>
cd <project-folder>
Create and activate a virtual environment:
python -m venv .venv
.venv\Scripts\activate

On macOS or Linux, activate it with source .venv/bin/activate.

Install the packages:
pip install -r requirements.txt
Create the database:
python manage.py migrate
Start the server:
python manage.py runserver
Open http://127.0.0.1:8000/ in a browser and register an account.

To use the Django admin, create a superuser with python manage.py createsuperuser and go to /admin/.

How the project is organised
manage.py
photoApp/
    models.py        User (custom, extends AbstractUser) and Post, plus the comment, bookmark and follow data
    forms.py         register, login, post and comment forms
    views.py         the page logic
    urls.py          the app's URLs
    templates/       layout.html and the page templates
    static/          styles.css
media/               uploaded pictures (created on the first upload, not stored in git)
Notes
This project uses a custom User model that extends Django's AbstractUser. It was set up before the first migration, which Django recommends.
Passwords are hashed by Django. Users are created with create_user, never by saving a plain password.
Uploaded pictures are checked for size (5 MB) and type (JPEG or PNG) in the form.
db.sqlite3 and the media/ folder are left out of the repository on purpose, so each person who runs the project starts with their own empty data.
The SECRET_KEY in settings.py is Django's default development key. It is fine for local use, but it should be replaced before the app is ever put online.