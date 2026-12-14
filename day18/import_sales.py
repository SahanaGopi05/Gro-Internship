import os
import pandas as pd
import psycopg
from dotenv import load_dotenv

load_dotenv()

# Read the cleaned CSV file
df = pd.read_csv("../day16/cleaned_sales.csv")

# Convert date column into Python dates
df["date"] = pd.to_datetime(df["date"]).dt.date

# Connect to PostgreSQL
with psycopg.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
) as conn:

    with conn.cursor() as cur:

        # Create the sales table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS day16_sales (
                id SERIAL PRIMARY KEY,
                date DATE,
                product VARCHAR(100),
                region VARCHAR(100),
                units NUMERIC(10, 2),
                price NUMERIC(10, 2),
                month INT,
                weekday VARCHAR(20),
                revenue NUMERIC(12, 2)
            )
        """)

        # Refresh the imported data to avoid duplicates on reruns
        cur.execute("TRUNCATE TABLE day16_sales RESTART IDENTITY")

        # Insert CSV records using parameterised queries
        query = """
            INSERT INTO day16_sales
            (date, product, region, units, price, month, weekday, revenue)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """

        cur.executemany(query, df.itertuples(index=False, name=None))

    print("Sales data imported successfully!")
    print("Total records imported:", len(df))