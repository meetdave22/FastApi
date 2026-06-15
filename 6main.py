from fastapi import FastAPI
app = FastAPI()
@app.post("/create_users")
def create_users(name:str,age:int,collage:str,sem :int):
    return {
        "messager": "user created",
        "data": {
            "name": name,
            "age": age,
            "collage": collage,
            "sem": sem
        }
    }