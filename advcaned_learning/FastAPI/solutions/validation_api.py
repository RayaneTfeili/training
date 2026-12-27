"""Solution FastAPI 3 : Validation Pydantic."""

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Users API")


class UserCreate(BaseModel):
    name: str = Field(min_length=2)
    email: str
    age: int = Field(ge=18)


@app.post("/users", status_code=201)
def create_user(user: UserCreate) -> dict[str, object]:
    return {
        "name": user.name,
        "email": user.email,
        "age": user.age,
    }
