# Student Management System – Python Capstone

A portfolio-ready REST API built with Python, Flask, and SQLite. It supports student CRUD operations, API-key authentication, input validation, structured modules, exception handling, and application logging.

## Features
- Create, read, update, and delete student records (CRUD).
- SQLite database with a unique email constraint.
- API-key authentication using the `X-API-Key` header.
- JSON responses and HTTP status codes.
- Input validation and database error handling.
- Rotating application log file at `logs/app.log`.
- Basic automated tests.

## Project structure
```text
Python-Capstone-Project/
├── app.py
├── auth.py
├── config.py
├── database.py
├── routes/
│   ├── __init__.py
│   └── students.py
├── utils/
│   ├── __init__.py
│   └── logging_config.py
├── tests/
│   └── test_api.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Requirements
- Python 3.9 or newer
- pip

## Setup
```bash
python -m venv venv
```
Windows:
```bash
venv\Scripts\activate
```
macOS/Linux:
```bash
source venv/bin/activate
```
Install dependencies:
```bash
python -m pip install -r requirements.txt
```

## Run
```bash
python app.py
```
Open `http://127.0.0.1:5000/` in a browser. The local SQLite database (`students.db`) is created automatically.

## Authentication
Add this header to protected requests:
```text
X-API-Key: my-secret-key
```
For local learning only, this is the default key. Before deployment, set a strong `API_KEY` environment variable and set `FLASK_DEBUG=0`. Never publish real secrets.

Windows PowerShell:
```powershell
$env:API_KEY="replace-with-a-strong-secret"
$env:FLASK_DEBUG="0"
python app.py
```

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API information |
| GET | `/health` | Health check |
| GET | `/students` | List all students |
| GET | `/students/<id>` | Get one student |
| POST | `/students` | Create a student |
| PUT | `/students/<id>` | Update a student |
| DELETE | `/students/<id>` | Delete a student |

Protected endpoints require the API key.

### Create a student (Postman)
- Method: `POST`
- URL: `http://127.0.0.1:5000/students`
- Headers: `X-API-Key: my-secret-key`, `Content-Type: application/json`
- Body → raw → JSON:
```json
{
  "name": "Menaka",
  "email": "menaka@example.com",
  "course": "Python"
}
```
A successful create returns `201 Created` and the new student ID.

### Other examples
```text
GET    http://127.0.0.1:5000/students
GET    http://127.0.0.1:5000/students/1
PUT    http://127.0.0.1:5000/students/1
DELETE http://127.0.0.1:5000/students/1
```
For PUT, send a JSON body such as `{"course":"Flask"}`. Use the actual ID returned by POST.

## Database schema
Table: `students`

| Column | Type | Constraint |
|---|---|---|
| id | INTEGER | Primary key, auto-increment |
| name | TEXT | Not null |
| email | TEXT | Not null, unique |
| course | TEXT | Not null |

## Architecture
```text
Postman / Client
      |
      | HTTP + JSON + X-API-Key
      v
Flask application (app.py)
      |
      +---- Authentication (auth.py)
      |
      +---- Student routes (routes/students.py)
      |
      +---- Database layer (database.py)
      |
      v
SQLite (students.db)

Errors and activity -> logs/app.log
```

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Logging and exception safety
- Application events and unexpected database failures are written to `logs/app.log`.
- Database connections are closed after each operation.
- Transactions are committed on success and rolled back on database errors.
- Invalid input, duplicate email, missing student, and unauthorized access return clear HTTP errors.

## Deployment note
This project is ready for local demonstration. For public deployment, use a production WSGI server, configure environment variables, disable debug mode, and use HTTPS. Do not deploy with the default API key.

## Demo video checklist
1. Start the application.
2. Open the health endpoint.
3. Create a student in Postman.
4. Retrieve all students and one student.
5. Update the student's course.
6. Delete the student.
7. Show the README and GitHub repository.

## Learning outcomes
Practised Python application structure, Flask routing, REST API design, SQLite database operations, validation, authentication, exception handling, logging, testing, and documentation.
