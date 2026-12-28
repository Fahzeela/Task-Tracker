## Problem 1: Hardcoded API key

**1. Line or function:** `API_KEY = "sk-test-12345-do-not-share"`

**2. What is wrong:** The API key is directly written in the Python code.

**3. Why it matters:** Someone could see or steal the key if the code is shared publicly.

**4. How I would fix it:** Store the key in a `.env` file and read it using `os.getenv()`.

## Problem 2: Missing input validation

**1. Line or function:** `class Task(BaseModel)`

**2. What is wrong:** The model does not check whether the ID is positive or the title is empty or too long.

**3. Why it matters:** Invalid task data can enter the application.

**4. How I would fix it:** Use Pydantic Field validation, such as `Field(gt=0)` and `Field(min_length=1, max_length=100)`.

## Problem 3: Missing 404 error

**1. Line or function:** `get_task()`

**2. What is wrong:** When a task is not found, the function returns an error dictionary instead of an HTTP 404 error.

**3. Why it matters:** The user may think the request was successful because the status code is 200.

**4. How I would fix it:** Use `raise HTTPException(status_code=404, detail="Task not found")`.

## Problem 4: Duplicate task IDs

**1. Line or function:** `create_task()`

**2. What is wrong:** The function allows users to create multiple tasks with the same ID.

**3. Why it matters:** Duplicate IDs can cause confusion when users search for or update tasks.

**4. How I would fix it:** Check whether the ID already exists before adding a new task. Return HTTP 400 if it exists.

## Problem 5: Incorrect delete response

**1. Line or function:** `delete_task()`

**2. What is wrong:** The function returns "Task deleted" even when the task does not exist.

**3. Why it matters:** The user receives a false success message.

**4. How I would fix it:** Return success only after deleting an existing task. Otherwise, return HTTP 404.

## Problem 6: API key passed through URL

**1. Line or function:** `def summary(key: str):`

**2. What is wrong:** The API key is passed through a URL query parameter (`?key=...`).

**3. Why it matters:** URLs can be stored in browser history and server logs, exposing the API key.

**4. How I would fix it:** Send the API key using a request header such as `X-API-Key` instead of a URL parameter.