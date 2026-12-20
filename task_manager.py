from pathlib import Path
import json
import os
import uuid

from task import Task


TASKS_FILE = Path(__file__).with_name("tasks.json")
list_of_tasks = []


def display_main_menu():
    print("### Task Manager ###")
    print("Welcome to the Task Manager!")
    print("### main menu v 1.0 ###")
    print()


def display_options():
    print("Options:")
    print("1. View tasks")
    print("2. Add task")
    print("3. Edit task")
    print("4. Delete task")
    print("5. Exit")
    print()


def task_to_data(task):
    return {
        "task_id": str(task.task_id),
        "title": task.title,
        "description": task.description,
        "due_date": task.due_date,
        "status": task.status,
    }


def load_tasks(path=None):
    tasks_file = Path(path) if path is not None else TASKS_FILE
    try:
        with tasks_file.open("r", encoding="utf-8") as file:
            tasks_data = json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as error:
        raise ValueError(f"{tasks_file} contains invalid JSON: {error}") from error

    if not isinstance(tasks_data, list):
        raise ValueError(f"{tasks_file} must contain a JSON list of tasks.")

    tasks = []
    required_fields = {"task_id", "title", "description", "due_date", "status"}
    for index, task_data in enumerate(tasks_data):
        if not isinstance(task_data, dict) or not required_fields.issubset(task_data):
            raise ValueError(f"Task at position {index + 1} in {tasks_file} is invalid.")

        tasks.append(
            Task(
                task_id=task_data["task_id"],
                title=task_data["title"],
                description=task_data["description"],
                status=task_data["status"],
                due_date=task_data["due_date"],
            )
        )
    return tasks


def save_tasks(tasks, path=None):
    tasks_file = Path(path) if path is not None else TASKS_FILE
    tasks_data = [task_to_data(task) for task in tasks]
    with tasks_file.open("w", encoding="utf-8") as file:
        json.dump(tasks_data, file, indent=2)


def list_all_tasks():
    if not list_of_tasks:
        print("No tasks available.")
        return

    for index, task in enumerate(list_of_tasks, start=1):
        print(f"{index}. {task}")


def view_task_screen():
    clear_terminal()
    print("Viewing tasks...")
    list_all_tasks()
    input("Press Enter to go back to main menu...")


def add_task(task):
    updated_tasks = [*list_of_tasks, task]
    save_tasks(updated_tasks)
    list_of_tasks.append(task)


def add_task_screen():
    clear_terminal()
    print("Adding a new task...")
    task_id = str(uuid.uuid4())
    task_name = input("Enter task name: ")
    task_description = input("Enter task description: ")
    task_due_date = input("Enter task due date: ")
    new_task = Task(
        task_id=task_id,
        title=task_name,
        description=task_description,
        status="pending",
        due_date=task_due_date,
    )
    add_task(new_task)
    print("Task added successfully.")
    input("Press Enter to go back to main menu...")


def get_task_index(prompt):
    try:
        task_number = int(input(prompt))
    except ValueError:
        print("Invalid task number.")
        return None

    index = task_number - 1
    if not 0 <= index < len(list_of_tasks):
        print("Invalid task number.")
        return None
    return index


def edit_task_screen():
    clear_terminal()
    print("Editing task...")
    list_all_tasks()
    if not list_of_tasks:
        input("Press Enter to go back to main menu...")
        return

    task_index = get_task_index("Enter task number to edit: ")
    if task_index is None:
        input("Press Enter to go back to main menu...")
        return

    current_task = list_of_tasks[task_index]
    task_name = input(f"Enter new task name (current: {current_task.title}): ") or current_task.title
    task_description = input(
        f"Enter new task description (current: {current_task.description}): "
    ) or current_task.description
    task_due_date = input(
        f"Enter new task due date (current: {current_task.due_date}): "
    ) or current_task.due_date
    task_status = input(
        f"Enter new task status (current: {current_task.status}): "
    ) or current_task.status
    updated_task = Task(
        task_id=str(current_task.task_id),
        title=task_name,
        description=task_description,
        status=task_status,
        due_date=task_due_date,
    )
    edit_task(task_index, updated_task)
    input("Press Enter to go back to main menu...")


def delete_task_screen():
    clear_terminal()
    print("Deleting task...")
    list_all_tasks()
    if not list_of_tasks:
        input("Press Enter to go back to main menu...")
        return

    task_index = get_task_index("Enter task number to delete: ")
    if task_index is None:
        input("Press Enter to go back to main menu...")
        return

    print(f"Are You sure you want to delete task {task_index + 1}...")
    confirmation = input("Type 'y' to confirm: ")
    if confirmation.lower() != "y":
        print("Deletion cancelled.")
        input("Press Enter to go back to main menu...")
        return

    delete_task(task_index)
    input("Deleted. Press Enter to go back to main menu...")


def delete_task(index):
    if not 0 <= index < len(list_of_tasks):
        print("Invalid task number.")
        return

    updated_tasks = list_of_tasks[:index] + list_of_tasks[index + 1 :]
    save_tasks(updated_tasks)
    list_of_tasks.pop(index)
    print("Task deleted successfully.")


def edit_task(index, new_task):
    if not 0 <= index < len(list_of_tasks):
        print("Invalid task number.")
        return

    updated_tasks = list_of_tasks.copy()
    updated_tasks[index] = new_task
    save_tasks(updated_tasks)
    list_of_tasks[index] = new_task
    print("Task updated successfully.")

def exit_program():
    clear_terminal()
    print("Goodbye!")
    input("Press Enter to exit...")
    exit()

def clear_terminal():
    os.system("cls" if os.name == "nt" else "clear")


def main():
    global list_of_tasks
    list_of_tasks = load_tasks()

    while True:
        clear_terminal()
        display_main_menu()
        display_options()
        choice = input("Enter your choice: ")
        print(f"You selected option {choice}")

        if choice == "1":
            view_task_screen()
        elif choice == "2":
            add_task_screen()
        elif choice == "3":
            edit_task_screen()
        elif choice == "4":
            delete_task_screen()
        elif choice == "5":
            exit_program()
        else:
            print("Invalid option")


if __name__ == "__main__":
    main()
