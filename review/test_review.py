
import pytest
from fastapi.testclient import TestClient

from review.review_me import app, tasks, Task

client = TestClient(app)


# Reset task data before each test
@pytest.fixture(autouse=True)
def reset_tasks():
    tasks.clear()
    tasks.append(Task(id=1, title="Learn Python"))


# Test 1: Missing task should return 404
def test_get_missing_task():
    response = client.get("/tasks/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"


# Test 2: Empty title should return 422
def test_empty_title():
    response = client.post(
        "/tasks",
        json={"id": 2, "title": ""}
    )

    assert response.status_code == 422


# Test 3: Title longer than 100 characters should return 422
def test_long_title():
    response = client.post(
        "/tasks",
        json={"id": 2, "title": "A" * 101}
    )

    assert response.status_code == 422


# Test 4: ID zero should return 422
def test_invalid_id():
    response = client.post(
        "/tasks",
        json={"id": 0, "title": "Test task"}
    )

    assert response.status_code == 422


# Test 5: Duplicate task ID should return 400
def test_duplicate_task_id():
    response = client.post(
        "/tasks",
        json={"id": 1, "title": "Another task"}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Task ID already exists"


# Test 6: Deleting missing task should return 404
def test_delete_missing_task():
    response = client.delete("/tasks/999")

    assert response.status_code == 404


# Test 7: Existing task should be deleted
def test_delete_existing_task():
    response = client.delete("/tasks/1")

    assert response.status_code == 200
    assert response.json()["message"] == "Task deleted"


# Test 8: Correct API key in header should work
def test_summary_correct_api_key(monkeypatch):
    monkeypatch.setenv("API_KEY", "test-secret")

    response = client.get(
        "/summary",
        headers={"X-API-Key": "test-secret"}
    )

    assert response.status_code == 200
    assert response.json()["total"] == 1


# Test 9: Wrong API key should return 401
def test_summary_wrong_api_key(monkeypatch):
    monkeypatch.setenv("API_KEY", "test-secret")

    response = client.get(
        "/summary",
        headers={"X-API-Key": "wrong-secret"}
    )

    assert response.status_code == 401


# Test 10: Missing API key should be rejected
def test_summary_missing_api_key():
    response = client.get("/summary")

    assert response.status_code == 422
