
"""
api_client.py

This module contains all logic for communicating with the backend API for task management.
It demonstrates the concept of an API contract and how the frontend interacts with the backend using HTTP requests.

========================
API Contract (Documentation)
========================

The API contract is an agreement between the frontend and backend about:
    - What endpoints exist
    - What data is sent and received
    - What format the data uses (usually JSON)

Backend API Endpoints:
---------------------
1. GET    /api/tasks/           -> List all tasks (JSON array)
2. POST   /api/tasks/           -> Create a new task (JSON: {"text": str})
3. GET    /api/tasks/<id>/      -> Get a single task
4. PUT    /api/tasks/<id>/      -> Update a task (JSON: {"text": str, "done": bool})
5. DELETE /api/tasks/<id>/      -> Soft delete a task

Task object format (JSON):
-------------------------
{
    "id": int,
    "text": str,
    "done": bool,
    "deleted": bool,
    "created_at": str,
    "updated_at": str
}

========================
API Client Functions
========================

Each function below corresponds to an API operation. They send HTTP requests to the backend and process the responses.

Usage Example:
--------------
tasks = get_tasks()           # Get all tasks
add_task("Buy milk")          # Add a new task
update_task(1, "Buy bread", True)  # Update task 1
delete_task(1)                # Soft delete task 1

========================
"""

import requests

API_BASE_URL = "http://localhost:8000/api/tasks/"


def get_tasks():
    """
    Fetch all tasks from the backend API.
    Returns:
        List[dict]: A list of task dictionaries, each matching the API contract format.
    Raises:
        requests.RequestException: If the request fails.
    """
    response = requests.get(API_BASE_URL)
    response.raise_for_status()
    return response.json()


def add_task(text):
    """
    Add a new task to the backend API.
    Args:
        text (str): The text of the new task.
    Returns:
        dict: The created task dictionary.
    Raises:
        requests.RequestException: If the request fails.
    """
    text2 = "fuck you"
    # response = requests.post(API_BASE_URL, json={"hotdog": 45, "text": text, "deleted": False, "text": text2, "text": "fuck you more"})
    # response = requests.post(API_BASE_URL, json={})
    response = requests.post(API_BASE_URL, json={"text": text})
    response.raise_for_status()
    return response.json()
    # return


def update_task(task_id, text, done):
    """
    Update a task's text and done status via the backend API.
    Args:
        task_id (int): The ID of the task to update.
        text (str): The new text for the task.
        done (bool): The done status of the task.
    Returns:
        dict: The updated task dictionary.
    Raises:
        requests.RequestException: If the request fails.
    """
    response = requests.put(f"{API_BASE_URL}{task_id}/", json={"text": text, "done": done})
    response.raise_for_status()
    return response.json()


def delete_task(task_id):
    """
    Soft delete a task via the backend API.
    Args:
        task_id (int): The ID of the task to delete.
    Returns:
        None
    Raises:
        requests.RequestException: If the request fails.
    """
    response = requests.delete(f"{API_BASE_URL}{task_id}/")
    response.raise_for_status()
