import requests

API_URL = "https://jsonplaceholder.typicode.com/posts/1"


def fetch_data(url=API_URL):
    """Fetch JSON from a public API. Returns {} on any failure."""
    try:
        response = requests.get(url, timeout=10)
    except requests.RequestException as error:
        print(f"Request failed: {error}")
        return {}
    if response.status_code == 200:
        return response.json()
    return {}


if __name__ == "__main__":
    post = fetch_data()
    print("Fetched Post Title:", post.get("title", "No title found"))
