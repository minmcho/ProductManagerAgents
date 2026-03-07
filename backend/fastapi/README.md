# Backend Services (FastAPI)

This is the backend component of the Product Manager Agent Platform, built using FastAPI with Python.

## Features
- RESTful API endpoints
- GraphQL support
- Authentication and authorization
- Data validation with Pydantic
- Async processing capabilities
- Integration with PostgreSQL and ChromaDB
- Compliance and regulation handling

## Architecture
- FastAPI framework with automatic API documentation
- Pydantic models for request/response validation
- SQLAlchemy for database interactions
- Celery for background tasks (optional)
- JWT token-based authentication
- GraphQL with Strawberry or Ariadne

## Requirements
- Python 3.11+
- Poetry or pip for dependency management
- PostgreSQL 14+
- ChromaDB

## Setup Instructions
1. Clone the repository
2. Navigate to the backend/fastapi directory
3. Create a virtual environment: `python -m venv venv`
4. Activate the virtual environment: `source venv/bin/activate` (Linux/Mac) or `venv\\Scripts\\activate` (Windows)
5. Install dependencies: `pip install -r requirements.txt`
6. Set up environment variables
7. Run the development server: `uvicorn main:app --reload`

## Environment Variables
- DATABASE_URL: PostgreSQL connection string
- CHROMADB_URL: ChromaDB connection string
- SECRET_KEY: Secret key for JWT tokens
- ALGORITHM: Algorithm for JWT encoding
- ACCESS_TOKEN_EXPIRE_MINUTES: Token expiration time