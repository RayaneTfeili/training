"""Exercice FastAPI 2 : CRUD en memoire."""

from fastapi import FastAPI

app = FastAPI()
tasks: dict[int, dict[str, object]] = {}


@app.post("/tasks")
def create_task(title: str):
    raise NotImplementedError


@app.get("/tasks")
def list_tasks():
    raise NotImplementedError


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    raise NotImplementedError


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    raise NotImplementedError
