# FastAPI Backend — REST API with JWT Auth

> Python backend with real JWT authentication, professional structure and development best practices.

---

## About

RESTful API built with **FastAPI** and authentication via **JSON Web Tokens (JWT)**, developed as a portfolio project focused on code quality, security and Python backend market standards.

---

## Features

- Full authentication with JWT (access token + refresh token)
- Secure password hashing with bcrypt
- Route protection with OAuth2 + Bearer Token
- Auto-generated documentation via Swagger UI and ReDoc
- Data validation with Pydantic v2
- ORM with SQLAlchemy
- Environment variables with python-dotenv

---

## Stack

| Technology | Version | Purpose |
|---|---|---|
| Python | 3.11+ | Main language |
| FastAPI | 0.110+ | Web framework |
| SQLAlchemy | 2.x | ORM |
| PostgreSQL | 15+ | Database |
| python-jose | latest | JWT tokens |
| passlib + bcrypt | latest | Password hashing |
| Pydantic | v2 | Validation and serialization |
| Uvicorn | latest | ASGI server |

---

## Project Structure

```
TASKFLOW-API-PYTHON/
├── app/
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── tasks.py       # Task routes
│   │   └── users.py       # User routes
│   ├── __init__.py
│   ├── auth.py            # JWT authentication logic
│   ├── database.py        # Database connection and session
│   ├── main.py            # Application entry point
│   └── models.py          # SQLAlchemy models
├── .env
├── requirements.txt
└── index.html
```

---

## Authentication Flow

```
POST /auth/register   →  Creates user (password hashed with bcrypt)
POST /auth/login      →  Returns JWT access_token
GET  /users/me        →  Returns profile (Bearer token required)
GET  /tasks           →  Lists authenticated user's tasks
POST /tasks           →  Creates a new task
PUT  /tasks/{id}      →  Updates a task
DELETE /tasks/{id}    →  Deletes a task
```

---

## Running Locally

### Requirements

- Python 3.11+
- PostgreSQL running locally

### Setup

```bash
# Clone the repository
git clone https://github.com/your-username/taskflow-api-python.git
cd taskflow-api-python

# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate       # Linux/macOS
.venv\Scripts\activate          # Windows

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your settings
```

### Environment Variables

```env
DATABASE_URL=postgresql://user:password@localhost:5432/taskflow_db
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Start

```bash
uvicorn app.main:app --reload
```

API will be available at `http://localhost:8000`

---

## Documentation

With the server running, access:

- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`

---

## Technical Decisions

- **Stateless JWT** with configurable expiration via environment variable
- **Router separation** (tasks, users) to keep the codebase organized and scalable
- **Dependency Injection** from FastAPI for authentication and database session on each route
- **Pydantic v2** for strict input validation and response serialization
- **SQLAlchemy** as ORM to abstract the database and make future DBMS changes easier

---

## License

[MIT](LICENSE)
