from book_operations import (
    add_book,
    find_book,
    update_book,
    delete_book
)

# Add a temporary test book
add_book("Python Testing Book", 1, 2026, 400)

# Find the newly added book
book = find_book(15)
print("Added book:", book)

# Update its price
update_book(15, 500)
print("Updated book:", find_book(15))

# Delete the test book
delete_book(15)
print("After deletion:", find_book(15))