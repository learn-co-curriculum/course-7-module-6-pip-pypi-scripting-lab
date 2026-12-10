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


def write_log(entries):
    """Write log entries to a date-stamped text file."""
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    with open(filename, "w", encoding="utf-8") as file:
        for entry in entries:
            file.write(f"{entry}\n")
    return filename


def main():
    post = fetch_data()
    post_title = post.get("title", "No title found")
    print("Fetched Post Title:", post_title)

    log_data = [
        "User logged in",
        "User updated profile",
        f"Fetched API Post: {post_title}",
        "Report exported",
    ]

    output_file = write_log(log_data)
    print(f"Log written to {output_file}")


if __name__ == "__main__":
    main()