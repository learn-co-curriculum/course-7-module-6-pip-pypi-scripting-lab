# Automating Python Projects with Pip, PyPi & Scripting

This project is a small Python automation script for a Moringa School lab.
It shows how to:

- write reusable Python functions
- use an external package from PyPi (`requests`)
- fetch data from an API
- create a log file using Python file I/O
- track dependencies for the project

## Project Files

- `lib/generate_log.py` - contains `generate_log()` and `fetch_data()`
- `testing/test_generate_log.py` - automated tests for `generate_log()`
- `Pipfile` / `Pipfile.lock` - Pipenv environment files
- `requirements.txt` - exported dependency list

## Requirements

- Python 3.10+ (the project Pipenv environment uses Python 3.10)
- `pipenv` installed
- Packages used by this project:
  - `requests` (for the API request)
  - `pytest` (for running tests)

## Setup

Install dependencies with Pipenv:

```bash
pipenv install
```

If you need to install development dependencies too:

```bash
pipenv install --dev
```

This project already includes a `.venv/` Pipenv environment in the repository workspace.
Use the existing Pipenv environment when running commands.

## What the Script Does

`generate_log(data)`:
- checks that `data` is a list
- creates a file named `log_YYYYMMDD.txt` (using today's date)
- writes each list item on its own line
- creates an empty file when given an empty list
- prints a confirmation message that includes the filename
- returns the filename

`fetch_data()`:
- sends a GET request to `https://jsonplaceholder.typicode.com/posts/1`
- uses a timeout and checks for HTTP errors
- returns the JSON response as a Python dictionary

When run as a script, `lib/generate_log.py` fetches one post, prints the title,
then creates an example log file.

## Run the Script

From the repository root, run:

```bash
pipenv run python lib/generate_log.py
```

You should see output similar to:

```text
Fetched Post Title: ...
Log written to log_YYYYMMDD.txt
```

The log file will be created in the current working directory.

## Run the Tests

Run the automated tests with:

```bash
pipenv run pytest -v
```

## Generate `requirements.txt`

The assignment asks for a `requirements.txt` file. You can regenerate it with:

```bash
pipenv requirements > requirements.txt
```

## Notes

- Generated `log_*.txt` files are ignored by Git.
- Virtual environment folders are ignored by Git.
