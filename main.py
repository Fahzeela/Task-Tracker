
import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

# Load environment variables from .env
load_dotenv()

# Create the FastAPI application
app = FastAPI(title="Task Tracker API")


# Define the Pydantic Task model with validation
class Task(BaseModel):
    id: int = Field(gt=0)
    title: str = Field(min_length=1, max_length=100)
    done: bool = False


# Store sample tasks
tasks = [
    Task(id=1, title="Learn Python", done=True),
    Task(id=2, title="Build FastAPI application", done=False),
    Task(id=3, title="Learn Git and GitHub", done=False)
]


# Root endpoint
@app.get("/")
def home():
    app_name = os.getenv("APP_NAME", "Task Tracker")
    return {"message": f"Welcome to {app_name}"}



# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "ok"}


# GET all tasks
@app.get("/tasks", response_model=list[Task])
def get_tasks():
    return tasks


# GET one task by its ID
@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):

    for task in tasks:
        if task.id == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# POST a new task
@app.post("/tasks", response_model=Task, status_code=201)
def create_task(task: Task):

    # Check whether the task ID already exists
    for existing_task in tasks:
        if existing_task.id == task.id:
            raise HTTPException(
                status_code=400,
                detail="Task ID already exists"
            )

    # Add the new task
    tasks.append(task)

    return task
