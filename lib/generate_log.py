from datetime import datetime


def generate_log(data):
    # Step 1: Validate input
    if not isinstance(data, list):
        raise ValueError("Data must be a list.")

    # Step 2: Generate filename with today's date
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # Step 3: Write log entries to the file
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # Step 4: Print confirmation
    print(f"Log written to {filename}")

    # Return filename so the tests can use it
    return filename
