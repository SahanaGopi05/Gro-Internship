
import pytest
from library import (
    Library,
    Book,
    BookNotFoundError,
    BookAlreadyBorrowedError,
    BookNotAvailableError
)


@pytest.fixture
def library(tmp_path):
    return Library(tmp_path / "books.json")


def test_add_book(library):
    library.add_book(Book("Python", "John"))
    assert len(library.books) == 1


def test_duplicate_book(library):
    library.add_book(Book("Python", "John"))
    with pytest.raises(ValueError):
        library.add_book(Book("Python", "John"))


def test_find_book(library):
    library.add_book(Book("Python", "John"))
    assert library.find_book("Python").author == "John"


def test_book_not_found(library):
    with pytest.raises(BookNotFoundError):
        library.find_book("Java")


def test_borrow_book(library):
    library.add_book(Book("Python", "John"))
    library.borrow_book("Python")
    assert library.find_book("Python").borrowed == True


def test_borrow_already_borrowed(library):
    library.add_book(Book("Python", "John"))
    library.borrow_book("Python")
    with pytest.raises(BookAlreadyBorrowedError):
        library.borrow_book("Python")


def test_return_book(library):
    library.add_book(Book("Python", "John"))
    library.borrow_book("Python")
    library.return_book("Python")
    assert library.find_book("Python").borrowed == False


def test_return_not_borrowed(library):
    library.add_book(Book("Python", "John"))
    with pytest.raises(BookNotAvailableError):
        library.return_book("Python")


def test_save_and_load(library, tmp_path):
    library.add_book(Book("Python", "John"))

    new_library = Library(tmp_path / "books.json")

    assert new_library.find_book("Python").author == "John"
