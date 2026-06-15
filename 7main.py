from fastapi import FastAPI
from pydantic import BaseNode1
app = FastAPI()
class user(BaseNode1):
    name:str
    age:int
@app.post("/create_user")
def create_user(user:user):
    return {
        "message": "User created successfully",
        "data": user.dict()
    }   