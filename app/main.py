
from fastapi import (
    FastAPI,
    Depends,
    HTTPException,
    Response,
    status,
)
from sqlalchemy.orm import Session

from app.models import Task, TaskCreate, TaskReplace, TaskUpdate
from app.database import get_db
from app import services


app = FastAPI(
    title="TaskFlow API",
    description="Task management backend service",
    version="0.3.0",
)


@app.get("/")
def root():
    return {
        "service": "TaskFlow API",
        "version": "0.3.0",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "taskflow-api",
    }


@app.get("/tasks", response_model=list[Task])
def list_tasks(db: Session = Depends(get_db)):
    return services.list_tasks(db)


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
):
    task = services.get_task(db, task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found",
        )

    return task


@app.post(
    "/tasks",
    response_model=Task,
    status_code=status.HTTP_201_CREATED,
)
def create_task(
    data: TaskCreate,
    db: Session = Depends(get_db),
):
    return services.create_task(db, data)


@app.put("/tasks/{task_id}", response_model=Task)
def replace_task(
    task_id: int,
    data: TaskReplace,
    db: Session = Depends(get_db),
):
    task = services.get_task(db, task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found",
        )

    return services.replace_task(db, task, data)


@app.patch("/tasks/{task_id}", response_model=Task)
def update_task(
    task_id: int,
    data: TaskUpdate,
    db: Session = Depends(get_db),
):
    task = services.get_task(db, task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found",
        )

    return services.update_task(db, task, data)


@app.delete(
    "/tasks/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
):
    task = services.get_task(db, task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found",
        )

    services.delete_task(db, task)

    return Response(status_code=204)

