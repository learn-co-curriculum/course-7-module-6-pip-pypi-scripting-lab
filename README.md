
# Python Automation Tool

## Description

A lightweight Python automation tool that demonstrates
file handling, API data collection, external packages,
and command-line scripting.

## Features

- Generates timestamped log files.
- Validates input data.
- Fetches information from a public API.
- Saves API results to a text file.
- Uses reusable Python functions.

## Requirements

- Python 3
- pip
- requests

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the project

Run the log generator:

```bash
python -m lib.generate_log
```

Run the API script:

```bash
python -m lib.fetch_data
```

Run the complete automation tool:

```bash
python main.py
```

## Testing

Run automated tests:

```bash
pytest -v
```

## Dependencies

Dependencies are documented in requirements.txt.
