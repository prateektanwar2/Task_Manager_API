## Task Manager API

## Project Overview
This is a RESTful API for a simple Task Manager application built with Django REST Framework.  
Users can register, authenticate using JWT tokens, and perform CRUD operations on their tasks.

---

## Features

- User Registration and JWT Authentication
- Create, Read, Update, Delete (CRUD) operations on tasks
- Pagination
- Interactive API documentation with Swagger and ReDoc

---

## Tech Stack

- Python
- Django
- Django REST Framework
- Simple JWT for authentication
- drf-yasg for API documentation
- SQLite DB

---

## Setup Instructions

### 1. Clone the repository

git clone <repository_url>
cd <repository_folder>


### 2. Install dependencies

pip install -r requirements.txt

### 4. Apply database migrations

python manage.py makemigrations
python manage.py migrate

### 5. Create a superuser (for admin access)

python manage.py createsuperuser

### 6. Run the development server

python manage.py runserver

---

### API Documentation

- Swagger: http://127.0.0.1:8000/swagger/
- ReDoc: http://127.0.0.1:8000/redoc/

### Authentication

- Obtain JWT Token:  
  `POST /api/token/` with JSON body:
{
"username": "yourusername",
"password": "yourpassword"
}

- Use the returned `access` token to authenticate API requests with header:  
`Authorization: Bearer <access_token>`

example generated token- 
{
    "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc1ODM2MDIxOCwiaWF0IjoxNzU4MjczODE4LCJqdGkiOiJhNmQ2ZDNjODNhMjk0Nzg3OTEwNzczZTBlMTI3MzE5YSIsInVzZXJfaWQiOiIxIn0.WoqUzD3LkpYtBKq7ukS6xBYi6Ge-9wy5-mLNTcaTef8",
    "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzU4Mjc0MTE4LCJpYXQiOjE3NTgyNzM4MTgsImp0aSI6IjkyM2ZjNDhkOTQ4ODQ4ZDdiMDI3MmY3YWZkMWIzNmMwIiwidXNlcl9pZCI6IjEifQ.w2ej6Ajqg1Bfg6nbC--Z9VeN-mAUG7R9p6apmRGp5h4"
}

### Example Requests

- Get all tasks

GET http://127.0.0.1:8000/api/tasks/
Headers: Authorization: Bearer <access_token>

text

- Create a new task:

POST http://127.0.0.1:8000/api/tasks/create/
Headers: Authorization: Bearer <access_token>
Body:
{
"title": "New Task",
"description": "Task details",
"completed": false
}

