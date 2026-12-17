import requests

# Fetch one post from a public API
def fetch_data():
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
    if response.status_code == 200:
        return response.json()
    return {}

# Save the post to a text file
def save_post(post, filename="post_output.txt"):
    with open(filename, "w") as file:
        file.write(f"Title: {post.get('title', 'No title found')}\n")
        file.write(f"Body: {post.get('body', '')}\n")
    print(f"Post saved to {filename}")

if __name__ == "__main__":
    post = fetch_data()
    print("Fetched Post Title:", post.get("title", "No title found"))
    save_post(post)
