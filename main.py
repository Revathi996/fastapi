from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

#Nested Schemas

class School(BaseModel):
    school_name: str
    class_name:int


class Address(BaseModel):
    city: str
    zip_code: int

class User(BaseModel):
    name: str
    age: int
    address: Address
    school_details:School


# @app.post("/create_user")
# def create_user(user:User):
#     return {"message":"User created", "data": user} 

@app.post("/create_user")
def create_user(user: User):
    return user

