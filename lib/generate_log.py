from datetime import datetime
import requests

def generate_log(data):
    if not isinstance(data, list):
        raise ValueError("Data must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


def fetch_data():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    response = requests.get(url)
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    post = fetch_data()

    log_data = [
        f"Post title: {post['title']}",
        f"Post body: {post['body']}"
    ]

    generate_log(log_data)
