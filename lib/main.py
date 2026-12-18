
import argparse
from task_manager import User

user = User("Joshua")

parser = argparse.ArgumentParser(
    description="Task Automation CLI Tool"
)

subparsers = parser.add_subparsers(
    dest="command",
    required=True
)

# Add task command
add_parser = subparsers.add_parser(
    "add-task",
    help="Add a new task"
)
add_parser.add_argument("title", help="Task title")

# Complete task command
complete_parser = subparsers.add_parser(
    "complete-task",
    help="Mark a task as completed"
)
complete_parser.add_argument(
    "task_number",
    type=int,
    help="Task number to complete"
)

# Display tasks command
subparsers.add_parser(
    "list-tasks",
    help="Display all tasks"
)

args = parser.parse_args()

if args.command == "add-task":
    user.add_task(args.title)
    print(f"Task added successfully: {args.title}")

elif args.command == "complete-task":
    if user.complete_task(args.task_number):
        print("Task marked as complete!")
    else:
        print("Invalid task number.")

elif args.command == "list-tasks":
    user.display_tasks()
