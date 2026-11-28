# Task API (CRUD)

A lightweight, in-memory To-Do List REST API built with Python and FastAPI.

## Setup & Run

To install dependencies and run the server locally:

```bash
pip install fastapi uvicorn
uvicorn main:app --reload
```

Once the server is running, open `http://localhost:8000/docs` in your browser to explore and test all endpoints via Swagger UI.

## API Endpoints

| HTTP Method | Path | Description | Status Codes |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Returns API metadata and root endpoints | `200 OK` |
| `GET` | `/health` | Server health check endpoint | `200 OK` |
| `GET` | `/tasks` | Lists all tasks in memory | `200 OK` |
| `GET` | `/tasks/{task_id}` | Retrieves a single task by ID | `200 OK`, `404 Not Found` |
| `POST` | `/tasks` | Creates a new task | `201 Created`, `400 Bad Request` |
| `PUT` | `/tasks/{task_id}` | Updates an existing task's title or status | `200 OK`, `400 Bad Request`, `404 Not Found` |
| `DELETE` | `/tasks/{task_id}` | Removes a task by ID | `204 No Content`, `404 Not Found` |

## Example `curl -i` Output

```bash
$ curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Buy milk"}'

HTTP/1.1 201 Created
content-type: application/json

{"id":4,"title":"Buy milk","done":false}
```

## Swagger UI Screenshot

![Swagger UI](swagger.png)