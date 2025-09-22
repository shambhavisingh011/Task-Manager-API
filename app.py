# app.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(
    title="Task Manager API",
    description="A simple Task Manager API with CRUD operations",
    version="1.0.0"
)

# Request/Response model
class Task(BaseModel):
    id: int
    Title: str
    Description: str

class TaskCreate(BaseModel):
    Title: str
    Description: str

Tasks: List[Task] = []
next_id = 1

@app.get("/", summary="Home")
def home():
    return {"message": "Welcome to Task Manager API!!"}

@app.post("/tasks", response_model=Task, summary="Create a new task")
def tasks_data(task: TaskCreate):
    global next_id
    new_task = Task(id=next_id, Title=task.Title, Description=task.Description)
    Tasks.append(new_task)
    next_id += 1
    return new_task

@app.get("/tasks", response_model=List[Task], summary="Get all tasks")
def get_tasks():
    return Tasks

@app.put("/tasks/{id}", response_model=Task, summary="Update a task")
def update_tasks(id: int, task: TaskCreate):
    for t in Tasks:
        if t.id == id:
            t.Title = task.Title
            t.Description = task.Description
            return t
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{id}", summary="Delete a task")
def delete_tasks(id: int):
    global Tasks
    for t in Tasks:
        if t.id == id:
            Tasks.remove(t)
            return {"message": "Task deleted successfully", "task": t}
    raise HTTPException(status_code=404, detail="Task not found")
