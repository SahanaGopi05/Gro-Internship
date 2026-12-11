import requests

urls = [
    "http://127.0.0.1:8000/",
    "http://127.0.0.1:8000/items/5",
    "http://127.0.0.1:8000/items?skip=2&limit=5&q=python",
    "http://127.0.0.1:8000/books",
    "http://127.0.0.1:8000/books/1",
    "http://127.0.0.1:8000/books/100"
]

for url in urls:
    response = requests.get(url)
    print("\nURL:", url)
    print("Status:", response.status_code)
    print("Response:", response.json())