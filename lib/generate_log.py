from datetime import datetime


def generate_log(data):
    # Validate that the input is a list
    if not isinstance(data, list):
        raise ValueError("Input data must be a list.")

    # Create today's filename
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # Write each entry to the file
    with open(filename, "w", encoding="utf-8") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # Confirm successful creation
    print(f"Log written to {filename}")

    return filename


if __name__ == "__main__":
    log_data = [
        "User logged in",
        "User updated profile",
        "Report exported"
    ]

    generate_log(log_data)
