from fastapi import FastAPI

app = FastAPI(title="Task Tracker API")


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/tasks")
def get_tasks():
    tasks = [
        {
            "id": 1,
            "title": "Learn Python",
            "done": True
        },
        {
            "id": 2,
            "title": "Build FastAPI application",
            "done": False
        },
        {
            "id": 3,
            "title": "Learn Git and GitHub",
            "done": False
        }
    ]

    return tasks