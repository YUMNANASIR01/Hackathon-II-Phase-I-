from typing import TypedDict

class Task(TypedDict):
    id: int
    title: str
    description: str
    due_date: str # YYYY-MM-DD
    status: str # "Pending" or "Completed"
