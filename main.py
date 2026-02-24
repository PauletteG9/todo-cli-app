import os

FILENAME = "tasks.txt"


def load_tasks():
    tasks = []
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as file:
            for line in file:
                task_id, name, status = line.strip().split("|")
                tasks.append({
                    "id": int(task_id),
                    "name": name,
                    "status": status
                })
    return tasks


def save_tasks(tasks):
    with open(FILENAME, "w") as file:
        for task in tasks:
            file.write(f"{task['id']}|{task['name']}|{task['status']}\n")


def add_task(tasks):
    name = input("Enter task: ")
    task_id = len(tasks)
    tasks.append({"id": task_id, "name": name, "status": "Pending"})
    print("Task added successfully!")


def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    print("\n--- Your Tasks ---")
    for task in tasks:
        print(f"{task['id']}. {task['name']} [{task['status']}]")
    print()


def delete_task(tasks):
    view_tasks(tasks)
    try:
        task_id = int(input("Enter task ID to delete: "))
        tasks[:] = [task for task in tasks if task["id"] != task_id]
        print("Task deleted successfully!")
    except:
        print("Invalid input.")


def mark_completed(tasks):
    view_tasks(tasks)
    try:
        task_id = int(input("Enter task ID to mark as completed: "))
        for task in tasks:
            if task["id"] == task_id:
                task["status"] = "Completed"
                print("Task marked as completed!")
                return
        print("Task not found.")
    except:
        print("Invalid input.")


def menu():
    tasks = load_tasks()

    while True:
        print("\n--- TO-DO LIST APP ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Mark Task as Completed")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_task(tasks)
            save_tasks(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            delete_task(tasks)
            save_tasks(tasks)

        elif choice == "4":
            mark_completed(tasks)
            save_tasks(tasks)

        elif choice == "5":
            save_tasks(tasks)
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()