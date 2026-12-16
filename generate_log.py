
from datetime import datetime


def generate_log(data):
    # Validate that the input is a list
    if not isinstance(data, list):
        raise ValueError("Input must be a list")

    # Create a filename using today's date
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # Write each entry into the log file
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # Display confirmation
    print(f"Log written to {filename}")

    # Return the filename
    return filename


def main():
    log_data = [
        "User logged in",
        "User updated profile",
        "Report exported"
    ]

    generate_log(log_data)


if __name__ == "__main__":
    main()
