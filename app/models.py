from typing import Literal
from pydantic import BaseModel, Field, ConfigDict

TaskStatus = Literal["pending", "in_progress", "completed"]

class TaskCreate(BaseModel):
	title: str = Field(min_length=1, max_length=200)
	description: str = Field(default="", max_length=1000)
	status: TaskStatus = "pending"

class TaskReplace(BaseModel):
	title: str = Field(min_length=1, max_length=200)
	description: str = Field(max_length=1000)
	status: TaskStatus

class TaskUpdate(BaseModel):
	title: str | None = Field(
		default=None, min_length=1, max_length=200
	)
	description: str | None = Field(
		default=None,max_length=1000
	)
	status: TaskStatus | None = None

class Task(TaskCreate):
	model_config = ConfigDict(from_attributes=True)

	id: int
