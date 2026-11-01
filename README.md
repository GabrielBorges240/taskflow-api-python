# TaskFlow API

REST API for task management built with FastAPI, PostgreSQL and JWT authentication.

## Features

- JWT authentication (register, login, protected routes)
- Password hashing with bcrypt
- Task CRUD scoped to the authenticated user
- Request validation with Pydantic v2
- Interactive docs via Swagger UI and ReDoc

## Tech Stack

Python 3.11, FastAPI, SQLAlchemy 2, PostgreSQL, python-jose, passlib (bcrypt), Pydantic v2, Uvicorn

## Getting Started

Requires Python 3.11+ and a running PostgreSQL instance.

```bash
git clone https://github.com/GabrielBorges240/taskflow-api-python.git
cd taskflow-api-python

python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env         # then edit with your values
uvicorn app.main:app --reload
```

Environment variables:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/taskflow_db
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Docs: `http://localhost:8000/docs` (Swagger) and `http://localhost:8000/redoc`

## Endpoints

| Method | Route | Description | Auth |
|--------|-------|-------------|------|
| POST | `/auth/register` | Create user | No |
| POST | `/auth/login` | Get access token | No |
| GET | `/users/me` | Current user profile | Yes |
| GET | `/tasks` | List your tasks | Yes |
| POST | `/tasks` | Create a task | Yes |
| PUT | `/tasks/{id}` | Update a task | Yes |
| DELETE | `/tasks/{id}` | Delete a task | Yes |

## Project Structure

```
app/
├── routers/
│   ├── tasks.py     # task routes
│   └── users.py     # user routes
├── auth.py          # JWT and password logic
├── database.py      # engine and session
├── models.py        # SQLAlchemy models
└── main.py          # app entry point
```
