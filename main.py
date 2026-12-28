import requests

def get_data():
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

    if response.status_code == 200:
        return response.json()

    return None


def save_data(data):
    with open("output.txt", "w") as file:
        file.write(str(data))


if __name__ == "__main__":
    data = get_data()

    if data:
        save_data(data)
        print("Data successfully saved to output.txt")
    else:
        print("Failed to retrieve data.")
