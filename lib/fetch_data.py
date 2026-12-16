import requests


def fetch_data():
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10)
    if response.status_code == 200:
        return response.json()
    return {}


if __name__ == "__main__":
    from generate_log import generate_log

    post = fetch_data()
    title = post.get("title", "No title found")
    print("Fetched Post Title:", title)
    generate_log([f"Fetched post title: {title}"])
