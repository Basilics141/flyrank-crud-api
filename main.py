from fastapi import FastAPI, Body
from fastapi.responses import JSONResponse

app = FastAPI(title="Task API", version="1.0")

tasks = [
    {"id": 1, "title": "Learn FastAPI", "done": True},
    {"id": 2, "title": "Build CRUD endpoints", "done": False},
    {"id": 3, "title": "Test in Swagger UI", "done": False}
]

@app.get("/", summary="API Info")
def read_root():
    """Returns API name, version, and available endpoints."""
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"]
    }

@app.get("/health", summary="Health Check")
def health_check():
    """Checks if the server is up and running."""
    return {"status": "ok"}

@app.get("/tasks", summary="List All Tasks")
def get_tasks():
    """Returns all tasks stored in memory."""
    return tasks

@app.get("/tasks/{task_id}", summary="Get Single Task")
def get_task(task_id: int):
    """Returns a single task by ID, or 404 if not found."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return JSONResponse(status_code=404, content={"error": f"Task {task_id} not found"})

@app.post("/tasks", summary="Create a New Task")
def create_task(payload: dict = Body(default={})):
    """Creates a new task and returns it with status 201."""
    title = payload.get("title")
    if not isinstance(title, str) or not title.strip():
        return JSONResponse(status_code=400, content={"error": "Title is required and cannot be empty"})
    
    next_id = max((task["id"] for task in tasks), default=0) + 1
    new_task = {"id": next_id, "title": title.strip(), "done": False}
    tasks.append(new_task)
    return JSONResponse(status_code=201, content=new_task)

@app.put("/tasks/{task_id}", summary="Update a Task")
def update_task(task_id: int, payload: dict = Body(default={})):
    """Updates an existing task's title and/or completion status."""
    task = next((t for t in tasks if t["id"] == task_id), None)
    if not task:
        return JSONResponse(status_code=404, content={"error": f"Task {task_id} not found"})

    if not isinstance(payload, dict) or ("title" not in payload and "done" not in payload):
        return JSONResponse(status_code=400, content={"error": "Provide title or done to update"})

    if "title" in payload:
        if not isinstance(payload["title"], str) or not payload["title"].strip():
            return JSONResponse(status_code=400, content={"error": "Title cannot be empty"})
        task["title"] = payload["title"].strip()

    if "done" in payload:
        if not isinstance(payload["done"], bool):
            return JSONResponse(status_code=400, content={"error": "Done must be true or false"})
        task["done"] = payload["done"]

    return task

@app.delete("/tasks/{task_id}", summary="Delete a Task")
def delete_task(task_id: int):
    """Deletes a task by ID and returns status 204."""
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            tasks.pop(i)
            return JSONResponse(status_code=204, content=None)
    return JSONResponse(status_code=404, content={"error": f"Task {task_id} not found"})