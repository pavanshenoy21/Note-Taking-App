# Notes API (Prototype)

A prototype backend for a **note-taking application** built with **FastAPI**.
This API allows users to register, authenticate, and manage personal notes securely.

The project focuses on building a clean backend architecture using modern Python backend tools and secure authentication practices.

## Tech Stack

* **FastAPI** – High performance Python web framework
* **SQLAlchemy** – ORM for database interactions
* **PostgreSQL** – Relational database
* **Passlib (Argon2)** – Secure password hashing
* **JWT (JSON Web Tokens)** – Authentication and authorization
* **Pydantic** – Data validation and serialization

## Features

* User registration
* Secure login authentication
* Password hashing using **Argon2**
* JWT-based authentication
* Create notes
* View notes belonging to a user
* Database interaction via **SQLAlchemy ORM**
* PostgreSQL backend

## Authentication Flow

1. User registers with a username and password.
2. Password is hashed using **Argon2** via Passlib.
3. User logs in using credentials.
4. Server generates a **JWT access token**.
5. Token is required to access protected endpoints such as creating or viewing notes.

## Project Structure

```
project/
│
├── main.py            # FastAPI application
├── models.py          # SQLAlchemy models
├── schemas.py         # Pydantic schemas
├── crud.py            # Database operations
├── database.py        # Database configuration
├── auth.py            # JWT authentication logic
└── requirements.txt
```

## Installation

### 1. Clone the repository

```
git clone https://github.com/yourusername/notes-api.git
cd notes-api
```

### 2. Create virtual environment

```
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Update the database URL inside your configuration file:

```
DATABASE_URL = "postgresql://user:password@localhost/dbname"
```

### 5. Run the server

```
uvicorn main:app --reload
```

Server will start at:

```
http://127.0.0.1:8000
```

## API Documentation

FastAPI automatically generates interactive API docs:

* Swagger UI:
  `http://127.0.0.1:8000/docs`

* ReDoc:
  `http://127.0.0.1:8000/redoc`

## Future Improvements

* Refresh tokens
* Note editing and deletion
* Tagging and categorization
* Pagination for notes
* Rate limiting
* Frontend integration

## Status

This project is currently a **prototype** and built for learning and experimentation with FastAPI authentication, database design, and backend architecture.
