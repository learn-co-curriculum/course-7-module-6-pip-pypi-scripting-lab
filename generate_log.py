from lib.generate_log import generate_log, fetch_data


if __name__ == "__main__":
    post = fetch_data()

    log_data = [
        f"Post title: {post['title']}",
        f"Post body: {post['body']}"
    ]

    generate_log(log_data)
