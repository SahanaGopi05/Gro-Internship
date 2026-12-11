
import json
import logging
from dataclasses import dataclass, asdict
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("library.log"),
        logging.StreamHandler()
    ],
    force=True
)

# Custom exceptions
class BookNotFoundError(Exception):
    pass


class BookAlreadyBorrowedError(Exception):
    pass


class BookNotAvailableError(Exception):
    pass


# Book dataclass
@dataclass
class Book:
    title: str
    author: str
    borrowed: bool = False


# Library class
class Library:

    def __init__(self, filename="books.json"):
        self.filename = Path(filename)
        self.books = []
        self.load_books()

    # Add a book
    def add_book(self, book):
        if self.find_book(book.title, raise_error=False):
            raise ValueError("Book already exists!")

        self.books.append(book)
        self.save_books()
        logging.info("Book added: %s", book.title)

    # Find a book
    def find_book(self, title, raise_error=True):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book

        if raise_error:
            raise BookNotFoundError("Book not found!")

        return None

    # Borrow a book
    def borrow_book(self, title):
        book = self.find_book(title)

        if book.borrowed:
            raise BookAlreadyBorrowedError("Book is already borrowed!")

        book.borrowed = True
        self.save_books()
        logging.info("Book borrowed: %s", title)

    # Return a book
    def return_book(self, title):
        book = self.find_book(title)

        if not book.borrowed:
            raise BookNotAvailableError("Book was not borrowed!")

        book.borrowed = False
        self.save_books()
        logging.info("Book returned: %s", title)

    # Save books to JSON
    def save_books(self):
        with open(self.filename, "w") as file:
            json.dump([asdict(book) for book in self.books], file, indent=4)

    # Load books from JSON
    def load_books(self):
        if self.filename.exists():
            with open(self.filename, "r") as file:
                data = json.load(file)

            self.books = [Book(**item) for item in data]
            logging.info("Books loaded successfully.")


# Main program
if __name__ == "__main__":

    library = Library()

    while True:
        print("\n===== LIBRARY MANAGEMENT =====")
        print("1. Add Book")
        print("2. Find Book")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                title = input("Enter book title: ")
                author = input("Enter author: ")

                library.add_book(Book(title, author))
                print("Book added successfully!")

            elif choice == "2":
                title = input("Enter book title: ")
                book = library.find_book(title)
                print(book)

            elif choice == "3":
                title = input("Enter book title: ")
                library.borrow_book(title)
                print("Book borrowed successfully!")

            elif choice == "4":
                title = input("Enter book title: ")
                library.return_book(title)
                print("Book returned successfully!")

            elif choice == "5":
                print("Goodbye!")
                break

            else:
                print("Invalid choice!")

        except (BookNotFoundError, BookAlreadyBorrowedError,
                BookNotAvailableError, ValueError) as error:
            print("Error:", error)
            logging.error("%s", error)
