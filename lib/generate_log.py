from datetime import datetime


def generate_log(data):
    """Write a list of log entries to a file named log_YYYYMMDD.txt.

    Args:
        data (list): Log entries (strings) to write, one per line.

    Returns:
        str: The name of the file that was written.

    Raises:
        ValueError: If `data` is not a list.
    """
    # STEP 1: Validate input
    if not isinstance(data, list):
        raise ValueError("Log data must be a list.")

    # STEP 2: Build a filename with today's date
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # STEP 3: Write each entry on its own line
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # STEP 4: Confirm and return the filename
    print(f"Log written to {filename}")
    return filename


if __name__ == "__main__":
    generate_log(["User logged in", "User updated profile", "Report exported"])
