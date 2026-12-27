"""Solution FastAPI 2 : CRUD en memoire."""

from fastapi import FastAPI, HTTPException

app = FastAPI(title="Tasks API")
tasks: dict[int, dict[str, object]] = {}
next_task_id = 1


@app.post("/tasks", status_code=201)
def create_task(title: str) -> dict[str, object]:
    global next_task_id

    if not title.strip():
        raise HTTPException(status_code=400, detail="Title cannot be empty")

    task = {"id": next_task_id, "title": title.strip(), "done": False}
    tasks[next_task_id] = task
    next_task_id += 1
    return task


@app.get("/tasks")
def list_tasks() -> list[dict[str, object]]:
    return list(tasks.values())


@app.get("/tasks/{task_id}")
def get_task(task_id: int) -> dict[str, object]:
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    return tasks[task_id]


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int) -> None:
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    del tasks[task_id]
