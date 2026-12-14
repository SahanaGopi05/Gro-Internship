import psycopg
import pandas as pd
from dotenv import load_dotenv
import os

load_dotenv()

# Connect to PostgreSQL
with psycopg.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
) as conn:

    # Fetch books from PostgreSQL
    df = pd.read_sql(
        "SELECT * FROM books",
        conn
    )

    print("Books DataFrame:")
    print(df)

    print("\nDataFrame Information:")
    print(df.info())