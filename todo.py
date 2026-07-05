# ============================
# TO-DO LIST APPLICATION
# ============================

tasks = []


# Function to add a task
def add_task():
    task = input("Enter the task: ")

    if task.strip() == "":
        print("Task cannot be empty!")
    else:
        tasks.append({"task": task, "completed": False})
        print("Task added successfully!")


# Function to view tasks
def view_tasks():
    if len(tasks) == 0:
        print("\nNo tasks available.")
    else:
        print("\n===== YOUR TASKS =====")
        for i, task in enumerate(tasks, start=1):
            status = "Completed" if task["completed"] else "Pending"
            print(f"{i}. {task['task']} [{status}]")


# Function to mark task as completed
def complete_task():
    view_tasks()

    if len(tasks) == 0:
        return

    try:
        number = int(input("Enter task number to mark as completed: "))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            print("Task marked as completed.")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


# Function to delete a task
def delete_task():
    view_tasks()

    if len(tasks) == 0:
        return

    try:
        number = int(input("Enter task number to delete: "))

        if 1 <= number <= len(tasks):
            removed = tasks.pop(number - 1)
            print(f"Deleted task: {removed['task']}")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


# Function to search tasks
def search_task():
    keyword = input("Enter keyword to search: ").lower()

    found = False

    print("\nSearch Results:")

    for i, task in enumerate(tasks, start=1):
        if keyword in task["task"].lower():
            status = "Completed" if task["completed"] else "Pending"
            print(f"{i}. {task['task']} [{status}]")
            found = True

    if not found:
        print("No matching task found.")


# Function to show statistics
def statistics():
    total = len(tasks)
    completed = 0

    for task in tasks:
        if task["completed"]:
            completed += 1

    pending = total - completed

    print("\n===== TASK STATISTICS =====")
    print("Total Tasks      :", total)
    print("Completed Tasks  :", completed)
    print("Pending Tasks    :", pending)


# Main Program
while True:

    print("\n==============================")
    print("      TO-DO LIST MENU")
    print("==============================")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Search Task")
    print("6. Task Statistics")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        complete_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        search_task()

    elif choice == "6":
        statistics()

    elif choice == "7":
        print("\nThank you for using the To-Do List!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 7.")