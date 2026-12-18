"""Fetch a public API record and write a dated text log."""

import argparse
from datetime import datetime
from pathlib import Path
from typing import Any

import requests

DEFAULT_API_URL = "https://jsonplaceholder.typicode.com/posts/1"


def fetch_data(url: str = DEFAULT_API_URL, timeout: float = 10) -> dict[str, Any]:
    """Fetch one JSON object and raise a useful error for failed responses."""
    response = requests.get(url, timeout=timeout)
    if response.status_code != 200:
        response.raise_for_status()
        raise requests.HTTPError(
            f"Expected HTTP 200 from {url}, received {response.status_code}"
        )

    data = response.json()
    if not isinstance(data, dict):
        raise ValueError("The API response must be a JSON object.")
    return data


def generate_log(data: list[str], output_dir: str | Path = ".") -> str:
    """Write each string in ``data`` to today's dated log and return its path."""
    if not isinstance(data, list):
        raise ValueError("data must be a list")
    if not all(isinstance(entry, str) for entry in data):
        raise ValueError("every log entry must be a string")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    output_path = Path(output_dir) / filename
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log written to {output_path}")
    return str(output_path)


def run_automation(url: str = DEFAULT_API_URL, output_dir: str | Path = ".") -> str:
    """Fetch the API record, format it, and save it in a dated text file."""
    post = fetch_data(url)
    entries = [
        f"Fetched from: {url}",
        "HTTP status: 200",
        f"Post ID: {post.get('id', 'unknown')}",
        f"Title: {post.get('title', 'No title found')}",
        f"Body: {post.get('body', 'No body found')}",
    ]
    return generate_log(entries, output_dir)


def main() -> int:
    """Parse command-line options and run the API-to-log workflow."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default=DEFAULT_API_URL, help="JSON API endpoint")
    parser.add_argument(
        "--output-dir",
        default=".",
        help="directory for the dated log (defaults to the current directory)",
    )
    args = parser.parse_args()

    try:
        run_automation(args.url, args.output_dir)
    except (requests.RequestException, ValueError) as error:
        print(f"Automation failed: {error}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
