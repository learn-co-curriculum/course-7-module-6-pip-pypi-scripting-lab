
# Python Automation Tool

## Description

A lightweight Python automation tool that uses external packages, retrieves data from a public API, and generates log files using Python File I/O.

## Features

- Generates dated log files.
- Fetches sample data from JSONPlaceholder API using `requests`.
- Saves activity records and API information into a `.txt` file.
- Validates input data.
- Uses modular Python functions.
- Tracks dependencies using `requirements.txt`.

## Project Structure

```text
course-7-module-6-pip-pypi-scripting-lab/
│
├── lib/
│   ├── __init__.py
│   └── generate_log.py
│
├── testing/
│   ├── __init__.py
│   └── test_generate_log.py
│
├── requirements.txt
├── .gitignore
├── README.md
└── pytest.ini
```

## Setup Instructions

### 1. Create a virtual environment

```bash
python -m venv venv
```

### 2. Activate the environment

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Project

Execute the automation script:

```bash
python -m lib.generate_log
```

The script fetches data from JSONPlaceholder and generates a dated text file containing activity records and API information.

Example output filename:

```text
log_20261216.txt
```

## Running Tests

Run the provided tests:

```bash
python -m pytest testing/test_generate_log.py -v
```

## Dependencies

- requests: Fetches information from the public API.
- pytest: Runs automated tests.

All dependencies are documented in `requirements.txt`.

To update dependencies, run:

```bash
pip freeze > requirements.txt
```

## Author

Samson Musto
