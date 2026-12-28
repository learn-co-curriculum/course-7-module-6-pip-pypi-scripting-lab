from datetime import datetime


def generate_log(log_data):
    if not isinstance(log_data, list):
        raise ValueError("Log data must be a list.")

    if not all(isinstance(entry, str) for entry in log_data):
        raise ValueError("Every log entry must be a string.")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

    return filename


if __name__ == "__main__":
    log_data = [
        "User logged in",
        "User updated profile",
        "Report exported"
    ]

    filename = generate_log(log_data)

    print(f"Log written to {filename}")
