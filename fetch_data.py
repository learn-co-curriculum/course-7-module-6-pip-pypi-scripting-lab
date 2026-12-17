import json
import requests


def fetch_data():
    url = "https://jsonplaceholder.typicode.com/posts/1"

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        print(f"Error fetching data: {error}")
        return {}


def save_data(data):
    with open("fetched_data.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print("Data saved to fetched_data.json")


if __name__ == "__main__":
    post = fetch_data()

    if post:
        print("Fetched Post Title:", post.get("title", "No title found"))
        save_data(post)
    else:
        print("No data was retrieved.")
