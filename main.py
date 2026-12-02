def display_menu():
    print("\n--- TO-DO LIST MANAGER ---")
    print("1. Add a new task")
    print("2. View all tasks")
    print("3. Mark a task as complete")
    print("4. Exit")


def add_task(tasks):
    title = input("Enter task title: ").strip()
    if not title:
        print("Error: Task title cannot be empty.")
        return
    tasks.append({"title": title, "completed": False})
    print(f"Task '{title}' added successfully.")


def list_tasks(tasks):
    if not tasks:
        print("No tasks available yet.")
        return
    print("\nYour Tasks:")
    for index, task in enumerate(tasks, start=1):
        status = "[Done]" if task["completed"] else "[Pending]"
        print(f"{index}. {status} {task['title']}")
    completed_count = sum(1 for task in tasks if task["completed"])
    print(f"\nSummary: {completed_count}/{len(tasks)} tasks completed.")


def mark_complete(tasks):
    list_tasks(tasks)
    if not tasks:
        return
    try:
        choice = int(input("Enter the task number to mark complete: "))
        if 1 <= choice <= len(tasks):
            tasks[choice - 1]["completed"] = True
            print(f"Marked '{tasks[choice - 1]['title']}' as complete.")
        else:
            print("Error: Task number out of range.")
    except ValueError:
        print("Error: Please enter a valid number.")


def main():
    tasks = []
    while True:
        display_menu()
        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            mark_complete(tasks)
        elif choice == "4":
            print("Exiting To-Do List Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
