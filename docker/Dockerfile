FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install uv
RUN pip install uv

# Copy project definition
COPY pyproject.toml README.md ./

# Create venv and install dependencies
RUN uv venv
RUN uv sync --no-dev

# Copy application code
COPY app ./app
COPY alembic ./alembic
COPY alembic.ini .
COPY static ./static

# Expose port
EXPOSE 8000

# Run command
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
