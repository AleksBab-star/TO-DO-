from fastapi import APIRouter,HTTPException, status
from pydantic import BaseModel
from uuid import uuid4

router = APIRouter(prefix="/tasks", tags=["Tasks"])

class TaskSchema(BaseModel):
    id: str
    title: str
    completed: bool

class TaskCreate(BaseModel):
    title: str

class TaskUpdate(BaseModel):
    title: str | None = None
    completed: bool | None = None


tasks: list[TaskSchema] = []

@router.get("/")
def read_tasks() -> list[TaskSchema]:
    return tasks

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate):
    new_task = TaskSchema(id=str(uuid4()), title=payload.title, completed=False)
    tasks.append(new_task)
    return new_task

@router.patch("/{task_id}")
def update_task( payload: TaskUpdate, task_id: str):
    for task in tasks:
        if task.id == task_id:
            if payload.title:
                task.title = payload.title
            if payload.completed is not None:
                task.completed = payload.completed
        return task
    raise HTTPException(status_code=404, detail="Task not found")

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id):
    for task in tasks:
        if task.id == task_id:
            tasks.remove(task)