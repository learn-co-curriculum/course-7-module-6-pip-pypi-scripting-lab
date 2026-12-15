# lib/generate_log.py
from datetime import datetime
import requests

def generate_log(data):
    if not isinstance(data, list):
        raise ValueError("Data must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log file {filename} created.")
    return filename

if __name__ == "__main__":
    try:
        response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
        response.raise_for_status()
        data = [f"Status: {response.status_code}", response.text]
    except Exception as e:
        data = [f"Error fetching data: {e}"]

    generate_log(data)