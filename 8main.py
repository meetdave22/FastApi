from fastapi import FastAPI
from pydantic import BaseNode1
app = FastAPI()
class address(BaseNode1):
    city:str
    pincode:int

class User(BaseNode1):
    name: str
    age: int
    address: address

@app.post("/create_User/")
def create_user(user: User):
   return user
