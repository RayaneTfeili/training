"""Exercice FastAPI 3 : Validation Pydantic."""

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


class UserCreate(BaseModel):
    name: str = Field(min_length=2)
    email: str
    age: int = Field(ge=18)


@app.post("/users")
def create_user(user: UserCreate):
    raise NotImplementedError
