
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db_models import TaskRecord
from app.models import TaskCreate, TaskReplace, TaskUpdate


def list_tasks(db: Session) -> list[TaskRecord]:
    statement = select(TaskRecord).order_by(TaskRecord.id)
    return list(db.scalars(statement).all())


def get_task(db: Session, task_id: int) -> TaskRecord | None:
    return db.get(TaskRecord, task_id)


def create_task(db: Session, data: TaskCreate) -> TaskRecord:
    task = TaskRecord(**data.model_dump())

    db.add(task)
    db.commit()
    db.refresh(task)

    return task


def replace_task(
    db: Session,
    task: TaskRecord,
    data: TaskReplace,
) -> TaskRecord:

    for field, value in data.model_dump().items():
        setattr(task, field, value)

    db.commit()
    db.refresh(task)

    return task


def update_task(
    db: Session,
    task: TaskRecord,
    data: TaskUpdate,
) -> TaskRecord:

    changes = data.model_dump(
        exclude_unset=True,
        exclude_none=True,
    )

    for field, value in changes.items():
        setattr(task, field, value)

    db.commit()
    db.refresh(task)

    return task


def delete_task(db: Session, task: TaskRecord) -> None:
    db.delete(task)
    db.commit()

