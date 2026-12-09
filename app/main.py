import logging
from contextlib import asynccontextmanager

from app.logging_config import configure_logging
from app.config import settings
from fastapi import (
    FastAPI,
    Depends,
    HTTPException,
    Response,
    status,
)
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.health import check_database_health
from app.models import Task, TaskCreate, TaskReplace, TaskUpdate
from app.database import get_db
from app import services
from time import perf_counter
from uuid import uuid4

from fastapi import Request

from fastapi.responses import JSONResponse
from sqlalchemy.exc import OperationalError

configure_logging()

logger = logging.getLogger("taskflow.api")

@asynccontextmanager
async def lifespan(app: FastAPI):
	logger.info(
		"Application started | version=%s | environment=%s",
		settings.app_version,
		settings.app_environment,
	)

	try:
		yield
	finally:
		logger.info("Application shutting down")

app = FastAPI(
	title=settings.app_name,
    	description="Task management backend service",
    	version=settings.app_version,
	lifespan=lifespan,
)

@app.middleware("http")
async def log_requests(request: Request, call_next):
	request_id = str(uuid4())
	request.state.request_id = request_id

	start_time = perf_counter()

	try:
		response = await call_next(request)
	except Exception as exc:
		duration_ms = (perf_counter() - start_time) * 1000

		logger.error(
			"Request failed | request_id=%s | "
			"method=%s | path=%s | "
			"duration_ms=%.2f | error_type=%s",
			request_id,
			request_method,
			request.url.path,
			duration_ms,
			type(exc).__name__,
		)

		raise

	duration_ms = (perf_counter() - start_time) * 1000

	response.headers["X-Request-ID"] = request_id

	logger.info(
		"Request completed | request_id=%s | "
		"method=%s | path=%s | status=%s | "
		"duration_ms=%.2f",
		request_id,
		request.method,
		request.url.path,
		response.status_code,
		duration_ms,
	)

	return response

@app.exception_handler(OperationalError)
async def database_error_handler(
	request: Request,
	exc: OperationalError,
):
	
	request_id  =  request.state.request_id

	logger.error(
		"Database operation failed | "
		"request_id=%s | error_type=%s",
		request_id,
		type(exc).__name__,
	)

	return JSONResponse(
		status_code=503,
		content={
			"detail": "Database operation unavailable",
			"request_id": request_id,
		},
	)

@app.get("/")
def root():
    return {
        "service": settings.app_name,
        "version": settings.app_version,
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "taskflow-api",
    }

@app.get("/health/live")
def liveness():
	return {
		"status": "healthy",
		"service": "taskflow-api",
	}

@app.get("/health/ready")
def readiness(request: Request, db: Session = Depends(get_db)):
	try:
		check_database_health(db)

	except SQLAlchemyError as exc:
		logger.warning(
			"Database health check failed | "
			"request_id=%s | error_type=%s",
			request.state.request_id,
			type(exc).__name__,
		)

		raise HTTPException(
			status_code=503,
			detail="Database unavailable",
		) from exc

	return {
		"status": "ready",
		"service": "taskflow-api",
		"database": "available",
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

