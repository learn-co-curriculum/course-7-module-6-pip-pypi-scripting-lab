from datetime import datetime
import requests

def generate_log(data):
    """Generate a log file containing the supplied entries."""

    # Step 1: Validate input
    if not isinstance(data, list):
        raise ValueError("Data must be a list.")

    # Step 2: Generate filename using today's date
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # Step 3: Write entries to the file
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # Step 4: Print confirmation
    print(f"Log written to {filename}")

    return filename


def fetch_data():
    """Fetch a sample post from a public API."""

    url = "https://jsonplaceholder.typicode.com/posts/1"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        print(f"Error fetching data: {error}")
        return {}


def main():
    """Run the automation tool."""

    log_data = [
        "User logged in",
        "User updated profile",
        "Report exported"
    ]

    # Fetch information from the public API
    post = fetch_data()

    if post:
        log_data.append(f"Fetched Post Title: {post.get('title', 'No title found')}")
        log_data.append(f"Fetched Post Body: {post.get('body', 'No body found')}")

    # Generate the log file
    generate_log(log_data)


if __name__ == "__main__":
    main()

