from itertools import count

from app.models import Task, TaskCreate, TaskReplace,TaskUpdate

tasks: dict[int, Task] = {}
task_ids = count(1)

def list_tasks() -> list[Task]:
	return list(tasks.values())

def get_task(task_id: int) -> Task | None:
	return tasks.get(task_id)

def create_task(data: TaskCreate)  -> Task:
	task_id = next(task_ids)

	task =Task(
		id=task_id,
		**data.model_dump()
	)

	tasks[task_id] = task
	return task

def replace_task(task_id: int, data: TaskReplace) -> Task:
	task = Task(
		id=task_id,
		**data.model_dump()
	)

	tasks[task_id] = task
	return task

def update_task(task_id: int, data: TaskUpdate) -> Task:
	existing_task = tasks[task_id]

	changes = data.model_dump(
		exclude_unset=True,
		exclude_none=True
	)

	updated_task = existing_task.model_copy(update=changes)

	tasks[task_id] = updated_task
	return updated_task

def delete_task(task_id:int) -> None:
	del tasks[task_id]
