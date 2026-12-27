"""Exercice FastAPI 1 : API minimale."""

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    # Retournez un dictionnaire contenant une cle "message".
    raise NotImplementedError


@app.get("/health")
def health():
    # Retournez un dictionnaire indiquant que l'API est disponible.
    raise NotImplementedError
