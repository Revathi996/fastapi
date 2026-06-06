from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

todos = []
user_list = []

class Todo(BaseModel):
    id:int
    title:str
    completed:bool

class User(BaseModel):
    name:str
    age: int

@app.post("/todos")
def create_todo(todo:Todo):
    todos.append(todo)
    return {"message":"TODO added","data":todo}

@app.get("/todos")
def get_todos():
    return todos

@app.post("/users")
def create_users(users:User):
    user_list.append(users)
    return {"message": "User added","data":users}

@app.get("/users")
def get_users():
    return user_list
