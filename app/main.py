
from fastapi import FastAPI, HTTPException, Response, status

from app.models import Task, TaskCreate, TaskReplace, TaskUpdate
from app import services

app = FastAPI(
	title="Taskflow API",
	description="Task management backend service",
	version="0.1.0"
)

@app.get("/")
def root():
	return {
		"service": "Taskflow API",
		"version": "0.1.0"
	}

@app.get("/health")
def health_check():
	return {
		"status": "healthy",
		"service": "taskflow-api"
	}

@app.get("/tasks", response_model=list[Task])
def list_tasks():
	return services.list_tasks()

@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
	task = services.get_task(task_id)

	if task is None:
		raise HTTPException(
			status_code=404,
			detail="Task not found"
		)

	return task

@app.post(
	"/tasks",
	response_model=Task,
	status_code=status.HTTP_201_CREATED
)
def create_task(data: TaskCreate):
	return  services.create_task(data)

@app.put("/tasks/{task_id}", response_model=Task)
def replace_task(task_id: int, data: TaskReplace):
	if services.get_task(task_id) is None:
		raise HTTPException(
			status_code=404,
			detail="Task not found"
		)
	
	return services.replace_task(task_id, data)

@app.patch("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, data: TaskUpdate):
	if services.get_task(task_id)is None:
		raise HTTPException(
			status_code=404,
			detail="Task not found"
		)
	
	return services.update_task(task_id, data)


@app.delete(
	"/tasks/{task_id}", 
	status_code=status.HTTP_204_NO_CONTENT
)
def delete_task(task_id: int):
	if services.get_task(task_id) is None:
		raise HTTPException(
			status_code=404,
			detail="Task not found"
		)

	services.delete_task(task_id)
	
	return Response(status_code=204)
