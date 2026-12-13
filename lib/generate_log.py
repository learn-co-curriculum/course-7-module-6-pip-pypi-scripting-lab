from datetime import datetime


def generate_log(data):
    # 1. Make sure we were given a list
    if not isinstance(data, list):
        raise ValueError("data must be a list")

    # 2. Build a filename with today's date
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # 3. Write one entry per line
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # 4. Confirm, and hand the filename back
    print(f"Log written to {filename}")
    return filename


if __name__ == "__main__":
    log_data = ["User logged in", "User updated profile", "Report exported"]
    generate_log(log_data)
    