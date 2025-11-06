# Investor Calls Agenda API

FastAPI application for managing investor calls agenda.

## Prerequisites

- Python 3.11+
- Docker & Docker Compose (optional)

## Local Development

### 1. Setup Virtual Environment

``````bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
``````

### 2. Install Dependencies

``````bash
pip install -r requirements.txt
``````

### 3. Run the Application

``````bash
uvicorn app.main:app --reload
``````

The API will be available at: `http://localhost:8000`

### 4. Access the API Documentation

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### 5. Health Check

``````bash
curl http://localhost:8000/health
``````

## Running with Docker

### Build and Run

``````bash
# Build the image
docker-compose build

# Start the service
docker-compose up -d

# View logs
docker-compose logs -f

# Stop the service
docker-compose down
``````

## Running Tests

``````bash
pytest tests/
``````

## Project Structure

``````
.
ג”ג”€ג”€ app/              # Application code
ג”‚   ג””ג”€ג”€ main.py       # FastAPI application
ג”ג”€ג”€ tests/            # Test files
ג”ג”€ג”€ infra/            # Infrastructure configurations
ג”ג”€ג”€ scripts/          # Utility scripts
ג”ג”€ג”€ docs/             # Documentation
ג”ג”€ג”€ requirements.txt  # Python dependencies
ג”ג”€ג”€ Dockerfile        # Multi-stage Docker build
ג”ג”€ג”€ docker-compose.yml # Docker Compose configuration
ג””ג”€ג”€ README.md         # This file
``````

## API Endpoints

- `GET /` - Root endpoint
- `GET /health` - Health check endpoint

## Security Notes

- Application runs as non-root user in Docker
- No secrets or sensitive data in code
- Use environment variables for configuration
- Keep dependencies updated
