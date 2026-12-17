# Automating Python Projects with Pip, PyPi & Scripting

## Project Overview

This project demonstrates Python automation using external packages, file handling, and reusable scripts.

The project:
- Generates a dated log file.
- Fetches external data using the requests package.
- Saves fetched data to a JSON file.
- Tracks Python dependencies in requirements.txt.

## Project Structure

- fetch_data.py
- lib/generate_log.py
- requirements.txt
- testing/test_generate_log.py
- pytest.ini
- README.md

## Requirements

- Python 3
- pip
- Internet connection for the API script

## Setup

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Generate a Log File

Run:

```bash
python lib/generate_log.py
```

The script creates a dated log file and prints a confirmation message.

The reusable generate_log(data) function accepts a list and raises a ValueError for invalid input.

## Fetch External Data

Run:

```bash
python fetch_data.py
```

The script fetches a sample post from JSONPlaceholder using requests and saves the response in fetched_data.json.

## Run Tests

```bash
python -m pytest -v
```

The tests check file creation, filename format, file contents, invalid input, and empty-list behavior.

## Dependency Management

Dependencies are recorded in requirements.txt.

To update the dependency list:

```bash
python -m pip freeze > requirements.txt
```

## Learning Outcomes

- Installing and managing packages with pip.
- Creating and using virtual environments.
- Writing reusable Python functions.
- Working with files.
- Fetching external data using requests.
- Running automated tests with pytest.
- Tracking dependencies for reproducibility.
