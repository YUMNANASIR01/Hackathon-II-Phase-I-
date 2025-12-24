import json
import os
from typing import List, Optional
from datetime import datetime
from src.models import Task

TASKS_FILE = "tasks.json"

def load_tasks() -> List[Task]:
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, 'r') as f:
        return json.load(f)

def save_tasks(tasks: List[Task]):
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=4)

def get_next_id(tasks: List[Task]) -> int:
    if not tasks:
        return 1
    return max(task['id'] for task in tasks) + 1

def add_task(tasks: List[Task], title: str, description: str, due_date: str) -> Task:
    new_task: Task = {
        "id": get_next_id(tasks),
        "title": title,
        "description": description,
        "due_date": due_date,
        "status": "Pending"
    }
    tasks.append(new_task)
    save_tasks(tasks)
    return new_task

def get_task_by_id(tasks: List[Task], task_id: int) -> Optional[Task]:
    return next((t for t in tasks if t['id'] == task_id), None)

def update_task(tasks: List[Task], task_id: int, new_title: Optional[str] = None, 
                new_description: Optional[str] = None, new_due_date: Optional[str] = None) -> Optional[Task]:
    task = get_task_by_id(tasks, task_id)
    if task:
        if new_title:
            task['title'] = new_title
        if new_description:
            task['description'] = new_description
        if new_due_date:
            try:
                datetime.strptime(new_due_date, '%Y-%m-%d') # Validate date format
                task['due_date'] = new_due_date
            except ValueError:
                # In a service layer, you might raise an error or return a status.
                # For now, we'll let the CLI handle input validation more directly.
                pass 
        save_tasks(tasks)
        return task
    return None

def mark_task_complete(tasks: List[Task], task_id: int) -> Optional[Task]:
    task = get_task_by_id(tasks, task_id)
    if task and task['status'] != 'Completed':
        task['status'] = 'Completed'
        save_tasks(tasks)
        return task
    return None

def delete_task(tasks: List[Task], task_id: int) -> bool:
    initial_len = len(tasks)
    tasks[:] = [task for task in tasks if task['id'] != task_id]
    if len(tasks) < initial_len:
        save_tasks(tasks)
        return True
    return False

def filter_tasks(tasks: List[Task], status_filter: Optional[str] = None) -> List[Task]:
    if status_filter:
        return [t for t in tasks if t['status'] == status_filter]
    return tasks
