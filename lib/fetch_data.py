
import requests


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


def save_data(data):
    """Save fetched data to a text file."""

    with open("api_results.txt", "w") as file:
        for key, value in data.items():
            file.write(f"{key}: {value}\n")

    print("API results saved to api_results.txt")


if __name__ == "__main__":
    post = fetch_data()

    if post:
        print("Fetched Post Title:", post.get("title", "No title found"))
        save_data(post)
