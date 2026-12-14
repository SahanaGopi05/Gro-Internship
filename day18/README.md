
# Day 18 – PostgreSQL with Python and FastAPI

## Project: Books API with PostgreSQL

### Technologies
- Python
- PostgreSQL
- Psycopg 3
- FastAPI
- Pandas
- Pydantic

### Features
- Python connection to PostgreSQL using environment variables.
- Parameterised SQL queries to prevent SQL injection.
- Book CRUD operations.
- Database transactions and rollback.
- Pandas integration with PostgreSQL.
- Import of 250 sales records from Day 16.
- FastAPI endpoints connected to PostgreSQL.
- API key authentication.
- Book statistics grouped by author.

### Setup

1. Create and activate a virtual environment.
2. Install dependencies:

   pip install "psycopg[binary]" python-dotenv pandas "fastapi" "uvicorn[standard]"

3. Configure database credentials and API_KEY in `.env`.
4. Initialize database tables:

   python init_db.py

5. Start the API:

   python -m uvicorn main:app --reload

6. Open http://127.0.0.1:8000/docs

### Database
Database name: training

Tables:
- authors
- books
- day16_sales

### Security
Credentials are stored in `.env`, which must not be committed to GitHub.
