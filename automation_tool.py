"""A small, non-interactive task automation CLI."""

import argparse
import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Sequence


@dataclass
class Task:
    """A task stored by the command-line automation tool."""

    id: int
    title: str
    completed: bool = False


class TaskManager:
    """Load, update, and persist tasks in a JSON file."""

    def __init__(self, storage_path: str | Path = "tasks.json") -> None:
        self.storage_path = Path(storage_path)

    def _load_tasks(self) -> list[Task]:
        if not self.storage_path.exists():
            return []
        with self.storage_path.open(encoding="utf-8") as file:
            records = json.load(file)
        if not isinstance(records, list):
            raise ValueError("Task storage must contain a JSON list.")
        return [Task(**record) for record in records]

    def _save_tasks(self, tasks: list[Task]) -> None:
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        with self.storage_path.open("w", encoding="utf-8") as file:
            json.dump([asdict(task) for task in tasks], file, indent=2)
            file.write("\n")

    def add_task(self, title: str) -> Task:
        """Add and persist a task, assigning the next available integer ID."""
        cleaned_title = title.strip()
        if not cleaned_title:
            raise ValueError("Task title cannot be empty.")
        tasks = self._load_tasks()
        task = Task(id=max((item.id for item in tasks), default=0) + 1, title=cleaned_title)
        tasks.append(task)
        self._save_tasks(tasks)
        return task

    def complete_task(self, task_id: int) -> Task | None:
        """Mark a task complete, returning None when its ID does not exist."""
        tasks = self._load_tasks()
        for task in tasks:
            if task.id == task_id:
                task.completed = True
                self._save_tasks(tasks)
                return task
        return None


class AutomationCLI:
    """Build and execute the task-management command-line interface."""

    def __init__(self, storage_path: str | Path = "tasks.json") -> None:
        self.manager = TaskManager(storage_path)
        self.parser = self._build_parser()

    @staticmethod
    def _build_parser() -> argparse.ArgumentParser:
        parser = argparse.ArgumentParser(description="Manage simple automation tasks.")
        parser.add_argument(
            "--storage",
            default=None,
            help="JSON task file (defaults to tasks.json in the current directory)",
        )
        actions = parser.add_subparsers(dest="action", required=True)
        add_parser = actions.add_parser("add-task", help="add a task")
        add_parser.add_argument("title", help="task description")
        complete_parser = actions.add_parser("complete-task", help="complete a task")
        complete_parser.add_argument("task_id", type=int, help="ID printed by add-task")
        return parser

    def run(self, args: Sequence[str] | None = None) -> int:
        """Execute a parsed action and print useful success/failure feedback."""
        options = self.parser.parse_args(args)
        self.manager = TaskManager(options.storage or self.manager.storage_path)
        try:
            if options.action == "add-task":
                task = self.manager.add_task(options.title)
                print(f"Added task #{task.id}: {task.title}")
                return 0

            task = self.manager.complete_task(options.task_id)
            if task is None:
                print(f"Task #{options.task_id} was not found.")
                return 1
            print(f"Completed task #{task.id}: {task.title}")
            return 0
        except (OSError, json.JSONDecodeError, TypeError, ValueError) as error:
            print(f"Task action failed: {error}")
            return 1


def main() -> int:
    """Run the task CLI."""
    return AutomationCLI().run()


if __name__ == "__main__":
    raise SystemExit(main())