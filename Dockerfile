# Dockerfile for FinAlly Backend
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY backend/pyproject.toml .
RUN pip install --no-cache-dir uv && \
    uv pip install --system -e .

# Copy application code
COPY backend/ ./backend/
WORKDIR /app/backend

# Create necessary directories
RUN mkdir -p db static

# Expose port
EXPOSE 8000

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Run the application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]