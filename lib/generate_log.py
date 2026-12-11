from datetime import datetime

import requests

API_URL = "https://jsonplaceholder.typicode.com/posts/1"


def fetch_data():
    """Fetch one post from a public API. Returns {} if anything goes wrong."""
    try:
        response = requests.get(API_URL, timeout=10)
    except requests.RequestException:
        return {}
    if response.status_code == 200:
        return response.json()
    return {}


def generate_log(entries, filename=None):
    """Write each entry on its own line to a dated .txt file."""
    # STEP 1: validate input
    if not isinstance(entries, list):
        raise ValueError("entries must be a list")

    # STEP 2: filename with today's date, e.g. log_20261211.txt
    if filename is None:
        filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # STEP 3: write the entries with file I/O
    with open(filename, "w") as file:
        for entry in entries:
            file.write(f"{entry}\n")

    # STEP 4: confirmation message
    print(f"Log written to {filename}")
    return filename


if __name__ == "__main__":
    post = fetch_data()
    post_title = post.get("title", "No title found")
    print("Fetched Post Title:", post_title)

    entries = [
        "User logged in",
        "User updated profile",
        f"Fetched API Post: {post_title}",
        "Report exported",
    ]
    generate_log(entries)