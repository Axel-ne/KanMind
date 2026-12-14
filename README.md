# KanMind

KanMind is a Django REST API for managing boards, tasks and comments.

## Technologies

- Python 3.15
- Django 6.1.3
- Django REST Framework
- SQLite

## Setup

Create and activate a virtual environment.

### Windows PowerShell

    python -m venv venv
    .\venv\Scripts\Activate.ps1

### Linux / macOS

    python3 -m venv venv
    source venv/bin/activate

Install the dependencies:

    pip install -r requirements.txt

Create the environment file from the provided template.

### Windows PowerShell

    Copy-Item .env.example .env

### Linux / macOS

    cp .env.example .env

Open the `.env` file and replace the placeholder with your own Django `SECRET_KEY`.

The `.env` file is not included in the repository for security reasons.

Apply the migrations:

    python manage.py migrate

Create a superuser:

    python manage.py createsuperuser

Start the development server:

    python manage.py runserver

The API is available at:

    http://127.0.0.1:8000/

The Django admin interface is available at:

    http://127.0.0.1:8000/admin/

## API

The API provides endpoints for:

- User registration and login
- Board management
- Task management
- Comments
- User email lookup

Protected endpoints require authentication using a Django REST Framework token.

Use the following header for authenticated requests:

    Authorization: Token <your-token>

## Development

To check the Django project for configuration errors:

    python manage.py check

To create new database migrations:

    python manage.py makemigrations

To apply database migrations:

    python manage.py migrate

## Authentication

Users can register using the registration endpoint and log in using the login endpoint.

After successful registration or login, the API returns an authentication token.

This token must be included in the Authorization header when accessing protected endpoints:

    Authorization: Token <your-token>

## Admin Interface

The Django admin interface can be accessed with the credentials of a previously created superuser:

    http://127.0.0.1:8000/admin/