from database import get_connection

with get_connection() as conn:
    with conn.cursor() as cur:
        with open("schema.sql", "r") as file:
            schema = file.read()

        cur.execute(schema)

print("Database tables initialized successfully!")