
from fastapi.testclient import TestClient
from main import app

# Create a TestClient for testing the FastAPI application
client = TestClient(app)


# Test 1: Check whether the health endpoint works
def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


# Test 2: Check whether the tasks endpoint returns a list
def test_get_tasks():
    response = client.get("/tasks")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


# Test 3: Check whether task with ID 1 is returned correctly
def test_get_task_by_id():
    response = client.get("/tasks/1")

    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "title": "Learn Python",
        "done": True
    }


# Test 4: Check whether a missing task returns 404
def test_task_not_found():
    response = client.get("/tasks/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}


# Test 5: Check whether a new task can be created
def test_create_task():
    new_task = {
        "id": 100,
        "title": "Learn Pytest",
        "done": False
    }

    response = client.post("/tasks", json=new_task)

    assert response.status_code == 201
    assert response.json() == new_task


# Test 6: Check whether an empty title is rejected
def test_empty_title():
    response = client.post(
        "/tasks",
        json={"id": 10, "title": "", "done": False}
    )

    assert response.status_code == 422


# Test 7: Check whether a title longer than 100 characters is rejected
def test_long_title():
    response = client.post(
        "/tasks",
        json={"id": 11, "title": "A" * 101, "done": False}
    )

    assert response.status_code == 422


# Test 8: Check whether ID 0 is rejected
def test_invalid_id():
    response = client.post(
        "/tasks",
        json={"id": 0, "title": "Learn Python", "done": False}
    )

    assert response.status_code == 422
