"""Write log entries to a timestamped file and fetch a sample post."""

from datetime import datetime


def generate_log(data):
    """Write each item of the list to log_YYYYMMDD.txt and return the filename."""
    if not isinstance(data, list):
        raise ValueError("data must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    with open(filename, "w", encoding="utf-8") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


def fetch_data():
    """Fetch a sample post from a public API. Returns {} if the request fails."""
    # Imported here so that logging still works if requests is not installed.
    import requests

    try:
        response = requests.get(
            "https://jsonplaceholder.typicode.com/posts/1", timeout=10
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print(f"Could not fetch data: {error}")
        return {}


if __name__ == "__main__":
    generate_log(["User logged in", "User updated profile", "Report exported"])
    post = fetch_data()
    print("Fetched Post Title:", post.get("title", "No title found"))