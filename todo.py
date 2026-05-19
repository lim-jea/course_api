from fastapi import APIRouter, Path
from model import Todo
todo_router = APIRouter()

todo_list = [
    {"id": 1, "task": "Buy groceries"},
    {"id": 2, "task": "Clean the house"},
    {"id": 3, "task": "Walk the dog"}
]

@todo_router.post("/todo")
async def add_todo(todo: Todo):
    todo_list.append(todo)
    return {
        "msg": "todo added successfully"
    }

@todo_router.get("/todo")
async def retrieve_todos():
    return {
            "todos": todo_list
    }
    
@todo_router.get("/todo/{todo_id}")
async def get_single_todo(todo_id: int = Path(..., description="The ID of the todo to retrieve")):
    for todo in todo_list:
        if todo["id"] == todo_id:
            return {
                "todo": todo
            }
    return {
        "msg": "todo not found"
    }
