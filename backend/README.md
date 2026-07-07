# ClinicOS

An AI-powered clinic management system.

## Setup

1. Navigate to the `backend` directory.
2. Create a virtual environment: `python -m venv venv`
3. Activate the virtual environment.
4. Install requirements: `pip install -r requirements.txt`
5. Copy `.env.example` to `.env` and fill in the database URL and secret key.
6. Initialize the database schema with Alembic: `alembic upgrade head`
    - (Note: You may need to generate the initial migration if not present: `alembic revision --autogenerate -m "Initial migration"`)
7. Run the development server: `uvicorn app.main:app --reload`

## Architecture

This project follows clean architecture principles with:
- **API**: FastAPI endpoints and dependencies.
- **Services**: Business logic.
- **Repositories**: Data access layer using SQLAlchemy.
- **Models**: Database schemas using SQLAlchemy ORM.
