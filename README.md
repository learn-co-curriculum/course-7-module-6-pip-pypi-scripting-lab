
# Automating Python Projects with Pip, PyPi & Scripting

This project contains two modular command-line automation examples:

- `generate_log.py` is the repository-root script/import entry point; its implementation in `lib/generate_log.py` fetches a JSON record from a public API, checks its HTTP status, and writes a dated text log.
- `automation_tool.py` is an object-oriented task CLI with `add-task` and `complete-task` actions. Task data is stored in a JSON file.

Both scripts avoid interactive prompts, use the current working directory by default, and include import-safe `if __name__ == "__main__"` entry points.

## Requirements and virtual environment

Use Python 3.10 or later. From the repository root, create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, activate it with:

```powershell
.venv\Scripts\Activate.ps1
```

Install the pinned dependencies (`requests` for the public API and `pytest` for tests):

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

To regenerate the dependency list after installing or changing packages, activate the environment and run:

```bash
pip freeze > requirements.txt
```

## Fetch API data and write a log

Run the API-to-file automation from the repository root:

```bash
python generate_log.py
```

It fetches `https://jsonplaceholder.typicode.com/posts/1`, verifies that the response status is HTTP 200, and writes the response fields and status to `log_YYYYMMDD.txt` in the current directory. A failed request or unexpected response is reported in the terminal and returns a non-zero exit status. The API endpoint and output directory can be changed without editing the script:

```bash
python generate_log.py --url https://jsonplaceholder.typicode.com/posts/2 --output-dir output
```

The reusable `generate_log(data)` function is importable from either `generate_log` or `lib.generate_log`. It accepts a list of strings, validates it, writes one line per entry to the dated file in the current working directory, and returns the output path.

## Manage tasks from the terminal

Add a task; the success message prints its numeric ID:

```bash
python automation_tool.py add-task "Review the API output"
```

Complete that task using the printed ID:

```bash
python automation_tool.py complete-task 1
```

By default, the CLI reads and writes `tasks.json` in the current directory. Supply an alternate path before the action when desired:

```bash
python automation_tool.py --storage output/tasks.json add-task "Run checks"
python automation_tool.py --storage output/tasks.json complete-task 1
```

The CLI prints a success or not-found/error message and uses an appropriate process exit code. Neither action asks for interactive input.

## Test

Run all repository tests from the project root with the virtual environment activated:

```bash
pytest
```

The API tests use mocked responses, so the test suite does not depend on network availability. Running the actual API script does require internet access.

## Git branch and pull request workflow

Create the branch once from an up-to-date `main` if it does not exist yet:

```bash
git checkout main
git pull origin main
git checkout -b feature-automation-tool
```

If the branch already exists, switch to it rather than creating it again:

```bash
git checkout feature-automation-tool
```

In this checkout, `feature-automation-tool` is already the active branch.

Stage, commit, and push the completed work:

```bash
git add .
git commit -m "Build Python automation CLI and API logger"
git push -u origin feature-automation-tool
```

On GitHub, open a pull request from `feature-automation-tool` into `main`. Review the changes, confirm automated grading/checks run against the latest commit, and merge the pull request into `main`. Then update the local `main` branch:

```bash
git checkout main
git pull origin main
```

If the repository was cloned directly rather than forked, ensure `origin` points to a repository where you have permission to push before pushing or opening the pull request.
