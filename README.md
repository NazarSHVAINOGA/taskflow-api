# TaskFlow API

Production-oriented task management API built with FastAPI and SQLAlchemy.

## Features

- JWT authentication
- User registration and login
- User-isolated task CRUD
- Status and priority filtering
- Async SQLite database
- Docker deployment
- Interactive OpenAPI documentation

## Run locally

```powers
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
copy .env.example .env
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs`.

## Test

```powers
pytest
ruff check .
```

## Docker

```powers
copy .env.example .env
docker compose up --build
```
