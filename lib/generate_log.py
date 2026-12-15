
from datetime import datetime


def generate_log(data):
    if not isinstance(data, list):
        raise ValueError("Input must be a list")

    today = datetime.now().strftime("%Y%m%d")
    filename = f"log_{today}.txt"

    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log file created successfully: {filename}")

    return filename


if __name__ == "__main__":
    sample_data = ["Entry one", "Entry two", "Entry three"]
    generate_log(sample_data)



