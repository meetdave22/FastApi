from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# In-memory storage
todos = []


class Todo(BaseModel):
    id: int
    title: str
    completed: bool


# Create Todo
@app.post("/todos/")
def create_todo(todo: Todo):
    todos.append(todo)

    return {
        "message": "Todo added",
        "data": todo
    }


# Get All Todos
@app.get("/todos/")
def get_todos():
    return {
        "message": "All todos",
        "data": todos
    }


# Get Todo by ID
@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            return {
                "message": "Todo found",
                "data": todo
            }

    return {"error": "Todo not found"}


# Update Todo
@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated_todo: Todo):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos[index] = updated_todo

            return {
                "message": "Todo updated",
                "data": updated_todo
            }

    return {"error": "Todo not found"}


# Delete Todo
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            deleted_todo = todos.pop(index)

            return {
                "message": "Todo deleted",
                "data": deleted_todo
            }

    return {"error": "Todo not found"}