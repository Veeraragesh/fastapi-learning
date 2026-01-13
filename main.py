from fastapi import FastAPI

employee = [
    {"id": 1, "name": "Alice"},
    {"id": 2, "name": "Bob"},
    {"id": 3, "name": "Charlie"}
]

user = [
    {"id": 1, "name": "David"},
    {"id": 2, "name": "Eva"},
    {"id": 3, "name": "Frank"}
]

app = FastAPI()

@app.get("/")
def view():
    return "Application is running"

#path parameter
@app.get("/emp/{id}")
def get_employees(id: int): 
    for e in employee:
        if e["id"] == id:
            return e
    return {"error": "Employee not found"}

#query parameter
@app.get("/user/")
def get_users(id: int):
    for u in user:
        if u["id"] == id:
            return u
    return {"error": "User not found"}


#request body
