# Basic RESTful API (Django & PostgreSQL)

A simple RESTful API for managing a **Movies** collection, built using Python, the Django REST Framework, and PostgreSQL. This project incorporates environment variables (`.env`) for secure database credentials and local configuration.

---

## Features

- **CRUD Operations**: Complete Create, Read, Update, and Delete capabilities for a movie repository using Django REST Framework serializers and views.
- **PostgreSQL Integration**: Robust relational data storage using PostgreSQL.
- **Environment Configuration**: Secure database credentials using system variables managed by `django-environ` or `python-dotenv`.
- **Development Server**: Automated live-reloading provided out-of-the-box by Django's native runserver utility.

---

## Project Structure

Based on the standard architecture for this variant, your project structure will look like this:

```text
├── movie_api/            # Django project configuration directory
│   ├── __init__.py
│   ├── settings.py       # Configuration settings (loads .env parameters)
│   ├── urls.py           # Core routing table configuration
│   └── wsgi.py
├── movies/               # Django application directory (Movies resource)
│   ├── migrations/       # Database migration tracking files
│   ├── __init__.py
│   ├── models.py         # Database Schema definitions (Movie model)
│   ├── serializers.py    # Maps model instances to JSON representations
│   ├── urls.py           # App-specific API routes
│   └── views.py          # Request handling logic (CRUD actions)
├── manage.py             # Django command-line execution utility
├── .env                  # Local environment configuration (Keep out of git!)
├── .gitignore            # Files to exclude from Git tracking
└── requirements.txt      # Project dependencies list
```
---

## Prerequisites
Ensure you have the following installed on your machine:

1. [Python 3.8+](https://www.python.org/)
2. PostgreSQL Database Server: If you need help installing and setting up PostgreSQL locally on a Windows machine, follow the official [EnterpriseDB PostgreSQL Windows Installation Guide.](https://www.enterprisedb.com/docs/supported-open-source/postgresql/installing/windows/)

---

## API Endpoints Reference

|HTTP Method|Endpoint|Description|Sample Body (JSON)|
|-|-|-|-|
|GET|/api/movies|Fetches all movies|None|
|GET|/api/movies/:id|Fetches a movie by its ID|None|
|POST|/api/movies|Creates a new movie entry|{"title": "Inception", "genre": "Sci-Fi", "year": 2010}|
|PUT|/api/movies/:id|Modifies an existing movie|{"year": 2011}|
|DELETE|/api/movies/:id|Removes a movie by its ID|None|


