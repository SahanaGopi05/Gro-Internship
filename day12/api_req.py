
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

try:
    response = requests.get(url, timeout=10)

    print("Status Code:", response.status_code)

    response.raise_for_status()

    data = response.json()

    print("User ID:", data["userId"])
    print("Title:", data["title"])
    print("Body:", data["body"])

except requests.exceptions.Timeout:
    print("Request timed out!")

except requests.exceptions.ConnectionError:
    print("Network connection failed!")

except requests.exceptions.RequestException as error:
    print("Request failed:", error)
