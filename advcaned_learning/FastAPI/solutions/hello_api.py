"""Solution FastAPI 1 : API minimale."""

from fastapi import FastAPI

app = FastAPI(title="Hello API")


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Hello, FastAPI"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
