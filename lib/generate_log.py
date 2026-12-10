from datetime import datetime
import requests


def fetch_data(url="https://jsonplaceholder.typicode.com/posts/1"):
    """Fetch JSON data from a public API."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"API request failed: {e}")
        return {}


def generate_log(log_data):
    """Write a list of log entries to a date-stamped text file and return the filename."""
    if not isinstance(log_data, list):
        raise ValueError("log_data must be a list of log entries")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    with open(filename, "w", encoding="utf-8") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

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