# RF-Client API Server

Backend server for RF-Client game client, built with FastAPI and Python 3.11.

## Features
- **Framework**: FastAPI (Async)
- **Database**: SQLite (Development) / MariaDB (Production ready via SQLAlchemy)
- **ORM**: SQLAlchemy AsyncIO
- **Authentication**: JWT (Bearer Token)
- **Admin Panel**: SQLAdmin (Chinese Interface)
- **Deployment**: Docker + Docker Compose

## Requirements
- Python 3.11+
- uv (Package Manager)

## Quick Start

### 1. Install Dependencies
```bash
uv sync
```

### 2. Initialize Database
```bash
uv run alembic upgrade head
uv run python init_db.py
```

### 3. Run Server
```bash
uv run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```
Server will be available at `http://localhost:8000` (or your IP).

### 4. Admin Panel
Access `http://localhost:8000/admin`.
- **Username**: admin
- **Password**: admin

## API Documentation
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Docker Deployment

1. Build and Run:
```bash
docker-compose up -d --build
```

2. Check Logs:
```bash
docker-compose logs -f
```

## Project Structure
- `app/api`: API Endpoints
- `app/models`: Database Models
- `app/schemas`: Pydantic Schemas
- `app/core`: Configuration & Security
- `app/admin`: Admin Panel Views
- `alembic`: Database Migrations
- `static`: Uploaded files and resources
