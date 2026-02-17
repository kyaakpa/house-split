from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()


@app.get("/")
def root():
    return {"message": "Welcome to HouseSplit API"}


class User(BaseModel):
    username: str
    email: str
    password: str


@app.post("/register")
async def register_user(user: User):
    return {"message": "User registered successfully", "user": user}
