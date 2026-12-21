
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Create the FastAPI application
app = FastAPI(title="Task Tracker API")


# Define the Pydantic Task model
class Task(BaseModel):
    id: int
    title: str
    done: bool


# Store sample tasks
tasks = [
    Task(id=1, title="Learn Python", done=True),
    Task(id=2, title="Build FastAPI application", done=False),
    Task(id=3, title="Learn Git and GitHub", done=False)
]


# Root endpoint
@app.get("/")
def home():
    return {"message": "Welcome to Task Tracker API"}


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

    # Search for the task using its ID
    for task in tasks:
        if task.id == task_id:
            return task

    # Return 404 if the task does not exist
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

    # Add the new task to the list
    tasks.append(task)

    return task
