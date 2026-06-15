from fastapi import FastAPI
app = FastAPI()
@app.get("/users")
def get_users(names: str = None, age: int = None):
    if names and age:
        return {"Message": f"Users with name {names} and age {age}."}
    elif names:
        return {"Message": f"Users with name {names}."}
    elif age:
        return {"Message": f"Users with age {age}."}
    else:
        return {"Message": "All users."}