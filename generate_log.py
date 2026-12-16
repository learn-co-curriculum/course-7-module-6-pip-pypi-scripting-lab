from lib.generate_log import generate_log


def main():
    log_data = [
        "User logged in",
        "User updated profile",
        "Report exported"
    ]

    generate_log(log_data)


if __name__ == "__main__":
    main()