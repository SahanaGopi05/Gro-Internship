# Library Management Tool

## Description
A Python-based Library Management Tool that allows users to add, find, borrow and return books.

## Features
- Add and search for books.
- Borrow and return books.
- Store book information using JSON.
- Load saved books when restarting the application.
- Custom exception handling.
- Logging of library activities.

## Technologies Used
- Python
- Dataclasses
- JSON
- Logging
- Pytest

## How to Run

Install pytest:

```bash
python -m pip install pytest
```

Run the application:

```bash
python library.py
```

## Run Tests

```bash
python -m pytest -v
```

## Files
- `library.py` – Main application.
- `test_library.py` – Automated tests.
- `books.json` – Stored book information.
- `library.log` – Activity logs.