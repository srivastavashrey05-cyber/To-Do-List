# Simple To-Do List Application

todo_list = []

# Function to display all tasks
def view_tasks():
    if not todo_list:
        print("\nNo tasks in the list.")
        return
    print("\n--- To-Do List ---")
    for idx, task in enumerate(todo_list, 1):
        status = "✓" if task["completed"] else "✗"
        print(f"{idx}. [{status}] {task['description']}")

# Function to add a task
def add_task():
    description = input("Enter task description: ").strip()
    if description:
        todo_list.append({"description": description, "completed": False})
        print("Task added successfully!")
    else:
        print("Task description cannot be empty.")

# Function to mark a task as completed
def mark_completed():
    view_tasks()
    if not todo_list:
        return
    try:
        task_number = int(input("Enter task number to mark as completed: "))
        if 1 <= task_number <= len(todo_list):
            todo_list[task_number - 1]["completed"] = True
            print("Task marked as completed!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

# Function to update a task
def update_task():
    view_tasks()
    if not todo_list:
        return
    try:
        task_number = int(input("Enter task number to update: "))
        if 1 <= task_number <= len(todo_list):
            new_description = input("Enter new task description: ").strip()
            if new_description:
                todo_list[task_number - 1]["description"] = new_description
                print("Task updated successfully!")
            else:
                print("Description cannot be empty.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

# Function to delete a task
def delete_task():
    view_tasks()
    if not todo_list:
        return
    try:
        task_number = int(input("Enter task number to delete: "))
        if 1 <= task_number <= len(todo_list):
            removed = todo_list.pop(task_number - 1)
            print(f"Task '{removed['description']}' deleted.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

# Function to display the main menu
def display_menu():
    print("\n===== To-Do List Menu =====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Mark Task as Completed")
    print("4. Update Task")
    print("5. Delete Task")
    print("6. Exit")

# Main loop
def main():
    while True:
        display_menu()
        choice = input("Choose an option (1-6): ")
        if choice == '1':
            view_tasks()
        elif choice == '2':
            add_task()
        elif choice == '3':
            mark_completed()
        elif choice == '4':
            update_task()
        elif choice == '5':
            delete_task()
        elif choice == '6':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()
