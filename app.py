from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Literal, Optional

app = FastAPI()

# In-memory list
tasks = []

# Pydantic Model
class Task(BaseModel):
    task_id: int
    title: str
    description: str
    status: Literal["pending", "in progress", "completed"]


# Model for updating only status
class TaskStatus(BaseModel):
    status: Literal["pending", "in progress", "completed"]


# POST - Add a new task
@app.post("/task")
def add_task(task: Task):
    tasks.append(task)
    return {
        "message": "Task added successfully",
        "task": task
    }


# GET - List all tasks with optional status filter
@app.get("/tasks")
def get_tasks(status: Optional[str] = None):

    if status:
        return [task for task in tasks if task.status == status]

    return tasks

# GET - Fetch a single task by ID
@app.get("/tasks/{task_id}")
def get_task(task_id: int):

    for task in tasks:
        if task.task_id == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )

# PATCH - Update only task status
@app.patch("/task/{task_id}/status")
def update_status(task_id: int, data: TaskStatus):

    for task in tasks:
        if task.task_id == task_id:
            task.status = data.status

            return {
                "message": "Task status updated successfully",
                "task": task
            }

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )
# change for branches