import os
from datetime import datetime
from src import services
from src.models import Task # Although Task is not directly used here, it's good for type hints if needed

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def cli_add_task(tasks):
    print("\n--------------------------------------------\n")
    clear_screen()
    print("--- Add a New Task ---")
    print("\n--------------------------------------------\n")
    title = input("Enter task title: ")
    description = input("Enter task description: ")
    while True:
        due_date_str = input("Enter due date (YYYY-MM-DD): ")
        try:
            datetime.strptime(due_date_str, '%Y-%m-%d')
            break
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")

    new_task = services.add_task(tasks, title, description, due_date_str)
    print(f"\n\u2705 Success: Task '{new_task['title']}' (ID: {new_task['id']}) was created.")
    input("\nPress Enter to continue...")

def cli_view_tasks(tasks, status_filter=None):
    clear_screen()
    if status_filter:
        print(f"--- Viewing {status_filter} Tasks ---")
    else:
        print("--- All Tasks ---")
    
    filtered_tasks = services.filter_tasks(tasks, status_filter)

    if not filtered_tasks:
        print("No tasks found.")
    else:
        for task in sorted(filtered_tasks, key=lambda x: x['id']):
            print(f"ID: {task['id']} - {task['title']}")
            print(f"  Description: {task['description']}")
            print(f"  Due Date: {task['due_date']}")
            print(f"  Status: {task['status']}")
            print("-" * 20)
    input("\nPress Enter to continue...")

def cli_update_task(tasks):
    clear_screen()
    print("--- Update a Task ---")
    try:
        task_id = int(input("Enter the ID of the task to update: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        input("\nPress Enter to continue...")
        return

    task = services.get_task_by_id(tasks, task_id)

    if task is None:
        print("Task not found.")
    else:
        print(f"Updating Task ID: {task_id} - {task['title']}")
        new_title = input(f"Enter new title (current: {task['title']}) or press Enter to keep: ")
        new_description = input(f"Enter new description (current: {task['description']}) or press Enter to keep: ")
        
        new_due_date = None
        while True:
            due_date_input = input(f"Enter new due date (YYYY-MM-DD, current: {task['due_date']}) or press Enter to keep: ")
            if not due_date_input:
                break
            try:
                datetime.strptime(due_date_input, '%Y-%m-%d')
                new_due_date = due_date_input
                break
            except ValueError:
                print("Invalid date format. Please use YYYY-MM-DD.")

        updated_task = services.update_task(tasks, task_id, 
                                            new_title if new_title else None, 
                                            new_description if new_description else None, 
                                            new_due_date)
        if updated_task:
            print("\n\u2705 Task updated successfully.")
        else:
            print("\nFailed to update task.")
    
    input("\nPress Enter to continue...")

def cli_mark_task_complete(tasks):
    clear_screen()
    print("--- Mark a Task as Complete ---")
    try:
        task_id = int(input("Enter the ID of the task to mark as complete: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        input("\nPress Enter to continue...")
        return

    task = services.get_task_by_id(tasks, task_id)

    if task is None:
        print("Task not found.")
    elif task['status'] == 'Completed':
        print("Task is already marked as complete.")
    else:
        completed_task = services.mark_task_complete(tasks, task_id)
        if completed_task:
            print(f"\n\u2705 Task '{completed_task['title']}' marked as complete.")
        else:
            print("\nFailed to mark task as complete.")
        
    input("\nPress Enter to continue...")

def cli_delete_task(tasks):
    clear_screen()
    print("--- Delete a Task ---")
    try:
        task_id = int(input("Enter the ID of the task to delete: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        input("\nPress Enter to continue...")
        return

    task = services.get_task_by_id(tasks, task_id)

    if task is None:
        print("Task not found.")
    else:
        confirm = input(f"Are you sure you want to delete task '{task['title']}' (ID: {task_id})? (y/n): ").lower()
        if confirm == 'y':
            if services.delete_task(tasks, task_id):
                print("\n\u2705 Task deleted successfully.")
            else:
                print("\nFailed to delete task.")
        else:
            print("\nDeletion cancelled.")
            
    input("\nPress Enter to continue...")

def main_menu():
    tasks = services.load_tasks()

    while True:
        clear_screen()
        print("--- To-Do List Menu ---")
        print("1. Add a new task")
        print("2. View all tasks")
        print("3. Update a task")
        print("4. Delete a task")
        print("5. Mark a task as complete")
        print("6. View pending tasks")
        print("7. View completed tasks")
        print("8. Exit")
        print("-----------------------")
        
        choice = input("Enter your choice (1-8): ")

        if choice == '1':
            cli_add_task(tasks)
        elif choice == '2':
            cli_view_tasks(tasks)
        elif choice == '3':
            cli_update_task(tasks)
        elif choice == '4':
            cli_delete_task(tasks)
        elif choice == '5':
            cli_mark_task_complete(tasks)
        elif choice == '6':
            cli_view_tasks(tasks, status_filter='Pending')
        elif choice == '7':
            cli_view_tasks(tasks, status_filter='Completed')
        elif choice == '8':
            print("Exiting To-Do application. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 8.")
            input("\nPress Enter to continue...")
