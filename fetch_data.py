import requests


def fetch_data():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1"
    )

    if response.status_code == 200:
        return response.json()

    return {}


def main():
    post = fetch_data()
    print("Fetched Post Title:", post.get("title", "No title found"))


if __name__ == "__main__":
    main()