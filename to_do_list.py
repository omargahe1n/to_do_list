def to_do_list_options():
    print("1. Add a task")
    print("2. View tasks")
    print("3. Remove a task")
    print("4. Exit")
    print("\nWhat would you like to do?")

def add_task(tasks):
    task = input("Enter the task description: ")
    tasks.append(task)
    print("Task added succcessfully!")

def view_tasks(tasks):
    if not tasks:
        print("No tasks recorded.")
        return
    print("\nTasks:")
    for i, task in enumerate(tasks, start=1):
        print(f"{i}, {task}")

def remove_task(tasks):
    if not tasks:
        print("No tasks to remove.")
        return
    view_tasks(tasks)
    try:
        index = int(input("Enter the task number to remove: ")) - 1
        if 0 <= index < len(tasks):
            removed_task = tasks.pop(index)
            print(f"Removed task: {removed_task}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")
    
def main():
    print("Welcome to the To-Do List Tracker!")
    tasks = []
    while True:
        to_do_list_options()
        choice = input("Enter your choice (1-4): ")
        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            remove_task(tasks)
        elif choice == '4':
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()