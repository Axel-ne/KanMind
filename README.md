# KanMind

KanMind is a Django REST API for managing boards, tasks and comments.

## Technologies

- Python 3.15
- Django
- Django REST Framework
- SQLite

## Setup

1. Create and activate a virtual environment.
2. Install the dependencies:
   pip install -r requirements.txt
3. Apply the migrations:
   python manage.py migrate
4. Start the development server:
   python manage.py runserver

## API

The API provides endpoints for:

- User registration and login
- Board management
- Task management
- Comments