import json
from pathlib import Path

DATA_DIR = Path.cwd() / "task_data"


def get_data_path():
    filename = input("Choose a JSON filename (for example, tasks.json): ").strip()

    # Accept a filename only, not a path to some other location.
    if not filename or Path(filename).name != filename:
        raise ValueError("Enter a filename only, not a folder path.")

    if not filename.endswith(".json"):
        filename += ".json"

    DATA_DIR.mkdir(exist_ok=True)
    return DATA_DIR / filename


def load_tasks(path):
    if not path.exists():
        return {}

    try:
        with path.open("r", encoding="utf-8") as file:
            tasks = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError(f"The file contains invalid JSON: {error}") from error

    if not isinstance(tasks, dict) or not all(
        isinstance(key, str) and isinstance(value, str)
        for key, value in tasks.items()
    ):
        raise ValueError("Expected a JSON object with task IDs and text values.")

    return tasks


def save_tasks(path, tasks):
    temp_path = path.with_suffix(".tmp")
    with temp_path.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)
        file.write("\n")
    temp_path.replace(path)


def add_task(path, tasks):
    description = input("Task description (or BACK to cancel): ").strip()
    if description.upper() == "BACK":
        return
    if not description:
        print("Task description cannot be empty.")
        return

    number = 1
    while f"task-{number}" in tasks:
        number += 1

    tasks[f"task-{number}"] = description
    save_tasks(path, tasks)
    print(f"Added task-{number}.")


def show_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return

    for task_id, description in tasks.items():
        print(f"{task_id}: {description}")


def delete_task(path, tasks):
    task_id = input("Enter the task ID to delete (for example, task-1): ").strip()

    if task_id not in tasks:
        print("That task ID was not found.")
        return

    del tasks[task_id]
    save_tasks(path, tasks)
    print(f"Deleted {task_id}.")


def main():
    try:
        path = get_data_path()
        tasks = load_tasks(path)
    except (ValueError, PermissionError) as error:
        print(f"Could not start: {error}")
        return

    while True:
        print("\n1) Add task\n2) Show tasks\n3) Delete task\n4) Exit")
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                add_task(path, tasks)
            elif choice == "2":
                show_tasks(tasks)
            elif choice == "3":
                delete_task(path, tasks)
            elif choice == "4":
                print("Goodbye!")
                break
            else:
                print("Choose 1, 2, 3, or 4.")
        except PermissionError:
            print("Permission denied while saving the task file.")
        except OSError as error:
            print(f"File operation failed: {error}")


if __name__ == "__main__":
    main()
