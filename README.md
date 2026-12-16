# Python Automation Tool: Log Generator

## Overview

This project is a Python automation tool that generates timestamped log files and retrieves external data through an API.

It demonstrates Python scripting, API integration, file handling, dependency management, and modular programming.

## Features

- Generates timestamped log files.
- Validates input data before generating logs.
- Retrieves sample data from the JSONPlaceholder API using Requests.
- Saves retrieved API information into text files.
- Handles invalid input and empty lists.
- Includes automated tests using pytest.
- Supports command-line execution.

## Technologies Used

- Python 3.10
- Requests
- Pytest
- Git and GitHub

## Project Structure

```text
course-7-module-6-pip-pypi-scripting-lab/
├── lib/
│   ├── __init__.py
│   ├── generate_log.py
│   └── fetch_data.py
├── testing/
│   ├── __init__.py
│   └── test_generate_log.py
├── requirements.txt
├── Pipfile
├── Pipfile.lock
├── pytest.ini
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd course-7-module-6-pip-pypi-scripting-lab
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

### 1. Generate a log file

Run:

```bash
python lib/generate_log.py
```

This generates a timestamped text file containing sample log entries.

### 2. Fetch data from an API

Run:

```bash
python lib/fetch_data.py
```

This script retrieves a sample post from the JSONPlaceholder API and saves its ID, title, and body into a timestamped log file.

API endpoint:

https://jsonplaceholder.typicode.com/posts/1

## Running Tests

Run:

```bash
pytest
```

The automated tests check:

- Log file creation.
- Correct timestamped filename.
- Correct file contents.
- Invalid input handling.
- Empty-list handling.

## Dependencies

Dependencies are recorded in `requirements.txt`.

To update the dependency file after installing packages, run:

```bash
pip freeze > requirements.txt
```

## Author

Honorine Kosgei