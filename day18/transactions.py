from book_operations import get_connection

try:
    with get_connection() as conn:
        with conn.cursor() as cur:

            # First write: Add a temporary author
            cur.execute(
                "INSERT INTO authors (name) VALUES (%s) RETURNING id",
                ("Temporary Author",)
            )

            author_id = cur.fetchone()[0]

            # Second write: Intentionally cause an error
            cur.execute(
                "INSERT INTO books (title, author_id, year, price) VALUES (%s, %s, %s, %s)",
                ("Test Book", 99999, 2026, 400)
            )

except Exception as error:
    print("Transaction failed:", error)
    print("Both operations were rolled back!")