import os
from datetime import datetime
from colorama import init, Fore, Style
from src import services
from src.models import Task # Although Task is not directly used here, it's good for type hints if needed

# Initialize colorama for Windows compatibility
init(autoreset=True)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def cli_add_task(tasks):
    print("\n--------------------------------------------\n")
    clear_screen()
    print(f"{Fore.CYAN}{Style.BRIGHT}--- Add a New Task ---{Style.RESET_ALL}")
    print("\n--------------------------------------------\n")
    title = input(f"{Fore.YELLOW}Enter task title: {Style.RESET_ALL}")
    description = input(f"{Fore.YELLOW}Enter task description: {Style.RESET_ALL}")
    while True:
        due_date_str = input(f"{Fore.YELLOW}Enter due date (YYYY-MM-DD): {Style.RESET_ALL}")
        try:
            datetime.strptime(due_date_str, '%Y-%m-%d')
            break
        except ValueError:
            print(f"{Fore.RED}Invalid date format. Please use YYYY-MM-DD.{Style.RESET_ALL}")

    new_task = services.add_task(tasks, title, description, due_date_str)
    print(f"\n{Fore.GREEN}\u2705 Success: Task '{new_task['title']}' (ID: {new_task['id']}) was created.{Style.RESET_ALL}")
    input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")

def cli_view_tasks(tasks, status_filter=None):
    clear_screen()
    if status_filter:
        print(f"{Fore.CYAN}{Style.BRIGHT}--- Viewing {status_filter} Tasks ---{Style.RESET_ALL}")
    else:
        print(f"{Fore.CYAN}{Style.BRIGHT}--- All Tasks ---{Style.RESET_ALL}")

    filtered_tasks = services.filter_tasks(tasks, status_filter)

    if not filtered_tasks:
        print(f"{Fore.YELLOW}No tasks found.{Style.RESET_ALL}")
    else:
        for task in sorted(filtered_tasks, key=lambda x: x['id']):
            status_color = Fore.GREEN if task['status'] == 'Completed' else Fore.YELLOW
            print(f"{Fore.WHITE}{Style.BRIGHT}ID: {task['id']} - {task['title']}{Style.RESET_ALL}")
            print(f"  {Fore.MAGENTA}Description: {task['description']}{Style.RESET_ALL}")
            print(f"  {Fore.BLUE}Due Date: {task['due_date']}{Style.RESET_ALL}")
            print(f"  {status_color}Status: {task['status']}{Style.RESET_ALL}")
            print(f"{Fore.CYAN}-{Style.RESET_ALL}" * 20)
    input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")

def cli_update_task(tasks):
    clear_screen()
    print(f"{Fore.CYAN}{Style.BRIGHT}--- Update a Task ---{Style.RESET_ALL}")
    try:
        task_id = int(input(f"{Fore.YELLOW}Enter the ID of the task to update: {Style.RESET_ALL}"))
    except ValueError:
        print(f"{Fore.RED}Invalid ID. Please enter a number.{Style.RESET_ALL}")
        input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        return

    task = services.get_task_by_id(tasks, task_id)

    if task is None:
        print(f"{Fore.RED}Task not found.{Style.RESET_ALL}")
    else:
        print(f"{Fore.WHITE}{Style.BRIGHT}Updating Task ID: {task_id} - {task['title']}{Style.RESET_ALL}")
        new_title = input(f"{Fore.YELLOW}Enter new title (current: {task['title']}) or press Enter to keep: {Style.RESET_ALL}")
        new_description = input(f"{Fore.YELLOW}Enter new description (current: {task['description']}) or press Enter to keep: {Style.RESET_ALL}")

        new_due_date = None
        while True:
            due_date_input = input(f"{Fore.YELLOW}Enter new due date (YYYY-MM-DD, current: {task['due_date']}) or press Enter to keep: {Style.RESET_ALL}")
            if not due_date_input:
                break
            try:
                datetime.strptime(due_date_input, '%Y-%m-%d')
                new_due_date = due_date_input
                break
            except ValueError:
                print(f"{Fore.RED}Invalid date format. Please use YYYY-MM-DD.{Style.RESET_ALL}")

        updated_task = services.update_task(tasks, task_id,
                                            new_title if new_title else None,
                                            new_description if new_description else None,
                                            new_due_date)
        if updated_task:
            print(f"\n{Fore.GREEN}\u2705 Task updated successfully.{Style.RESET_ALL}")
        else:
            print(f"\n{Fore.RED}Failed to update task.{Style.RESET_ALL}")

    input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")

def cli_mark_task_complete(tasks):
    clear_screen()
    print(f"{Fore.CYAN}{Style.BRIGHT}--- Mark a Task as Complete ---{Style.RESET_ALL}")
    try:
        task_id = int(input(f"{Fore.YELLOW}Enter the ID of the task to mark as complete: {Style.RESET_ALL}"))
    except ValueError:
        print(f"{Fore.RED}Invalid ID. Please enter a number.{Style.RESET_ALL}")
        input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        return

    task = services.get_task_by_id(tasks, task_id)

    if task is None:
        print(f"{Fore.RED}Task not found.{Style.RESET_ALL}")
    elif task['status'] == 'Completed':
        print(f"{Fore.YELLOW}Task is already marked as complete.{Style.RESET_ALL}")
    else:
        completed_task = services.mark_task_complete(tasks, task_id)
        if completed_task:
            print(f"\n{Fore.GREEN}\u2705 Task '{completed_task['title']}' marked as complete.{Style.RESET_ALL}")
        else:
            print(f"\n{Fore.RED}Failed to mark task as complete.{Style.RESET_ALL}")

    input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")

def cli_delete_task(tasks):
    clear_screen()
    print(f"{Fore.CYAN}{Style.BRIGHT}--- Delete a Task ---{Style.RESET_ALL}")
    try:
        task_id = int(input(f"{Fore.YELLOW}Enter the ID of the task to delete: {Style.RESET_ALL}"))
    except ValueError:
        print(f"{Fore.RED}Invalid ID. Please enter a number.{Style.RESET_ALL}")
        input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        return

    task = services.get_task_by_id(tasks, task_id)

    if task is None:
        print(f"{Fore.RED}Task not found.{Style.RESET_ALL}")
    else:
        confirm = input(f"{Fore.RED}Are you sure you want to delete task '{task['title']}' (ID: {task_id})? (y/n): {Style.RESET_ALL}").lower()
        if confirm == 'y':
            if services.delete_task(tasks, task_id):
                print(f"\n{Fore.GREEN}\u2705 Task deleted successfully.{Style.RESET_ALL}")
            else:
                print(f"\n{Fore.RED}Failed to delete task.{Style.RESET_ALL}")
        else:
            print(f"\n{Fore.YELLOW}Deletion cancelled.{Style.RESET_ALL}")

    input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")

def main_menu():
    tasks = services.load_tasks()

    while True:
        clear_screen()
        print(f"{Fore.CYAN}{Style.BRIGHT}--- To-Do List Menu ---{Style.RESET_ALL}")
        print(f"{Fore.GREEN}1.{Style.RESET_ALL} Add a new task")
        print(f"{Fore.BLUE}2.{Style.RESET_ALL} View all tasks")
        print(f"{Fore.YELLOW}3.{Style.RESET_ALL} Update a task")
        print(f"{Fore.RED}4.{Style.RESET_ALL} Delete a task")
        print(f"{Fore.MAGENTA}5.{Style.RESET_ALL} Mark a task as complete")
        print(f"{Fore.YELLOW}6.{Style.RESET_ALL} View pending tasks")
        print(f"{Fore.GREEN}7.{Style.RESET_ALL} View completed tasks")
        print(f"{Fore.RED}8.{Style.RESET_ALL} Exit")
        print(f"{Fore.CYAN}-----------------------{Style.RESET_ALL}")

        choice = input(f"{Fore.WHITE}{Style.BRIGHT}Enter your choice (1-8): {Style.RESET_ALL}")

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
            print(f"{Fore.GREEN}Exiting To-Do application. Goodbye!{Style.RESET_ALL}")
            break
        else:
            print(f"{Fore.RED}Invalid choice. Please enter a number between 1 and 8.{Style.RESET_ALL}")
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
