import os
import json
import pytest
from src import services
from src.models import Task

# Use a specific, temporary file for testing
TEST_TASKS_FILE = "test_tasks.json"

@pytest.fixture(autouse=True)
def temporary_tasks_file():
    """
    Fixture to ensure each test function gets a clean slate.
    It provides a clean tasks file before the test and removes it after.
    """
    # Set the TASKS_FILE used by the services module to our test file
    original_tasks_file = services.TASKS_FILE
    services.TASKS_FILE = TEST_TASKS_FILE

    # Ensure the file is empty before the test
    if os.path.exists(TEST_TASKS_FILE):
        os.remove(TEST_TASKS_FILE)

    yield # This is where the test runs

    # Clean up the file after the test
    if os.path.exists(TEST_TASKS_FILE):
        os.remove(TEST_TASKS_FILE)
    
    # Restore the original TASKS_FILE path
    services.TASKS_FILE = original_tasks_file


def test_add_task():
    """
    Tests if a single task can be added correctly.
    """
    tasks = services.load_tasks()
    assert len(tasks) == 0

    new_task = services.add_task(tasks, "Test Task", "Test Description", "2025-12-31")
    
    # Check if the returned task is correct
    assert new_task['title'] == "Test Task"
    assert new_task['status'] == "Pending"
    assert new_task['id'] == 1

    # Check if the task was saved correctly
    saved_tasks = services.load_tasks()
    assert len(saved_tasks) == 1
    assert saved_tasks[0]['title'] == "Test Task"

def test_delete_task():
    """
    Tests if a task can be deleted correctly.
    """
    tasks = services.load_tasks()
    # Add a task to delete
    services.add_task(tasks, "Task to Delete", "Delete me", "2025-01-01")
    
    saved_tasks = services.load_tasks()
    assert len(saved_tasks) == 1
    task_id_to_delete = saved_tasks[0]['id']

    # Delete the task
    delete_successful = services.delete_task(saved_tasks, task_id_to_delete)
    assert delete_successful is True

    # Verify the task is gone
    final_tasks = services.load_tasks()
    assert len(final_tasks) == 0

def test_delete_non_existent_task():
    """
    Tests if delete_task handles a non-existent task ID gracefully.
    """
    tasks = services.load_tasks()
    # Add a task
    services.add_task(tasks, "Existing Task", "I exist", "2025-01-01")
    
    # Attempt to delete a task that doesn't exist
    delete_successful = services.delete_task(tasks, 999) # 999 is a non-existent ID
    assert delete_successful is False

    # Verify that the original task is still there
    final_tasks = services.load_tasks()
    assert len(final_tasks) == 1

def test_get_next_id():
    """
    Tests if the next ID is calculated correctly.
    """
    tasks = []
    assert services.get_next_id(tasks) == 1

    # Add a task
    services.add_task(tasks, "First Task", "Desc 1", "2025-01-01")
    assert services.get_next_id(tasks) == 2

    # Add another task
    services.add_task(tasks, "Second Task", "Desc 2", "2025-01-02")
    assert services.get_next_id(tasks) == 3

    # Manually create a task with a higher ID to ensure max() works
    tasks.append({'id': 10, 'title': 'Manual Task', 'description': 'desc', 'due_date': '2025-01-03', 'status': 'Pending'})
    assert services.get_next_id(tasks) == 11
