
import json
from datetime import datetime
from pathlib import Path

TASKS_FILE = Path("tasks.json")


def load_tasks():
    """Load tasks from the JSON file."""
    if not TASKS_FILE.exists():
        return []

    try:
        with open(TASKS_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks):
    """Save tasks to the JSON file."""
    with open(TASKS_FILE, "w") as file:
        json.dump(tasks, file, indent=4)


def add_task(tasks, subject, title, due_date):
    """Add a new task after validating its information."""
    if not subject.strip() or not title.strip():
        raise ValueError("Subject and title cannot be empty.")

    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format.")

    task = {
        "subject": subject.strip(),
        "title": title.strip(),
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)
    return task


def complete_task(tasks, task_number):
    """Mark a task as completed."""
    if task_number < 1 or task_number > len(tasks):
        raise ValueError("Invalid task number.")

    tasks[task_number - 1]["completed"] = True


def delete_task(tasks, task_number):
    """Delete a task using its number."""
    if task_number < 1 or task_number > len(tasks):
        raise ValueError("Invalid task number.")

    return tasks.pop(task_number - 1)


def show_statistics(tasks):
    """Return the total, completed, and pending task counts."""
    total = len(tasks)
    completed = sum(1 for task in tasks if task["completed"])
    pending = total - completed

    return {
        "total": total,
        "completed": completed,
        "pending": pending
    }


def main():
    tasks = load_tasks()

    while True:
        print("\n========== StudyMate ==========")
        print("1. Add a new task")
        print("2. View all tasks")
        print("3. Mark task as completed")
        print("4. Delete a task")
        print("5. Show statistics")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            subject = input("Enter subject: ")
            title = input("Enter task title: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")

            try:
                add_task(tasks, subject, title, due_date)
                save_tasks(tasks)
                print("Task added successfully!")
            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "2":
            if not tasks:
                print("No tasks found.")
            else:
                print("\nYour Tasks:")
                for number, task in enumerate(tasks, start=1):
                    status = "Completed" if task["completed"] else "Pending"

                    print(f"\n{number}. {task['title']}")
                    print(f"   Subject: {task['subject']}")
                    print(f"   Due date: {task['due_date']}")
                    print(f"   Status: {status}")

        elif choice == "3":
            try:
                number = int(input("Enter task number: "))
                complete_task(tasks, number)
                save_tasks(tasks)
                print("Task marked as completed!")
            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "4":
            try:
                number = int(input("Enter task number: "))
                deleted = delete_task(tasks, number)
                save_tasks(tasks)
                print(f"Deleted task: {deleted['title']}")
            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "5":
            stats = show_statistics(tasks)
            print("\n========== Statistics ==========")
            print(f"Total tasks: {stats['total']}")
            print(f"Completed tasks: {stats['completed']}")
            print(f"Pending tasks: {stats['pending']}")

        elif choice == "6":
            print("Thank you for using StudyMate!")
            break

        else:
            print("Invalid choice. Please choose from 1 to 6.")


if __name__ == "__main__":
    main()
