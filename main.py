
from lib.generate_log import generate_log
from lib.fetch_data import fetch_data, save_data


def main():
    log_data = [
        "Automation started",
        "Data collection completed",
        "Automation finished"
    ]

    generate_log(log_data)

    post = fetch_data()

    if post:
        save_data(post)


if __name__ == "__main__":
    main()
