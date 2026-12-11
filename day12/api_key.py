
import os

# Read API key from environment variable
api_key = os.environ.get("MY_API_KEY")

# Check whether the key exists
if not api_key:
    raise ValueError("API key is missing! Please set MY_API_KEY.")

print("API key loaded successfully!")
