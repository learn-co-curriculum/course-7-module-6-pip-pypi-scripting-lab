import requests
from generate_log import generate_log


def fetch_data():
    # Send a request to the API
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1"
    )

    # Check whether the request was successful
    if response.status_code == 200:
        return response.json()

    return {}


if __name__ == "__main__":
    post = fetch_data()

    if post:
        log_data = [
            f"Post ID: {post.get('id')}",
            f"Post Title: {post.get('title')}",
            f"Post Body: {post.get('body')}"
        ]

        generate_log(log_data)
    else:
        print("Unable to retrieve data from the API.")