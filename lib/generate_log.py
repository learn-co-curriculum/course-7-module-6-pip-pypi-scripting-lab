from datetime import datetime


def generate_log(data):
    """Write each entry in data to a dated log file."""
    # Step 1: only accept a list
    if not isinstance(data, list):
        raise ValueError("data must be a list")

    # Step 2: build today's filename, e.g. log_20261214.txt
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # Step 3: write one entry per line
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # Step 4: confirm, and return the name (the tests need it)
    print(f"Log written to {filename}")
    return filename


def fetch_data():
    """Fetch a sample post from a public API."""
    import requests

    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1", timeout=10
    )
    if response.status_code == 200:
        return response.json()
    return {}


if __name__ == "__main__":
    post = fetch_data()
    title = post.get("title", "No title found")
    print("Fetched Post Title:", title)
    generate_log(["User logged in", "User updated profile", title])