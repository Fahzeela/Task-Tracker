
import os
import hmac

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel, Field

# Load environment variables
load_dotenv()

app = FastAPI(title="Task Review API")


# Task model with input validation
class Task(BaseModel):
    id: int = Field(gt=0)
    title: str = Field(min_length=1, max_length=100)
    done: bool = False


# Sample task data
tasks = [
    Task(id=1, title="Learn Python")
]


# Get a task by ID
@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# Create a new task
@app.post("/tasks", response_model=Task, status_code=201)
def create_task(task: Task):
    for existing_task in tasks:
        if existing_task.id == task.id:
            raise HTTPException(
                status_code=400,
                detail="Task ID already exists"
            )

    tasks.append(task)
    return task


# Delete a task
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            tasks.remove(task)
            return {"message": "Task deleted"}

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# Summary endpoint using an API key header
@app.get("/summary")
def summary(x_api_key: str = Header(..., alias="X-API-Key")):

    expected_key = os.getenv("API_KEY")

    if not expected_key:
        raise HTTPException(
            status_code=500,
            detail="API key is not configured"
        )

    if not hmac.compare_digest(x_api_key, expected_key):
        raise HTTPException(
            status_code=401,
            detail="Wrong API key"
        )

    return {"total": len(tasks)}
