from datetime import datetime


def generate_log(data):
    # STEP 1: Validate input
    if not isinstance(data, list):
        raise ValueError("Log data must be a list of strings.")

    # STEP 2: Filename with today's date, e.g. log_20261216.txt
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # STEP 3: Write entries using File I/O
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # STEP 4: Confirmation message
    print(f"Log written to {filename}")
    return filename


if __name__ == "__main__":
    generate_log(["User logged in", "User updated profile", "Report exported"])