
import requests
import json


def fetch_data():
    """
    Fetch a post from the JSONPlaceholder public API.
    """
    url = "https://jsonplaceholder.typicode.com/posts/1"

    try:
        response = requests.get(url, timeout=10)

        # Check whether the request was successful
        response.raise_for_status()

        # Convert JSON response into a Python dictionary
        data = response.json()

        return data

    except requests.RequestException as error:
        print(f"Error fetching data: {error}")
        return None


def save_data(data):
    """
    Save the fetched data into a text file.
    """
    if data is None:
        print("No data available to save.")
        return

    filename = "api_data.txt"

    with open(filename, "w") as file:
        file.write(json.dumps(data, indent=4))

    print(f"Data successfully saved to {filename}")


def main():
    """
    Main function that controls the automation process.
    """
    print("Fetching data from API...")

    data = fetch_data()

    if data is not None:
        print("Data fetched successfully!")
        print("Post Title:", data.get("title"))

        save_data(data)


if __name__ == "__main__":
    main()
