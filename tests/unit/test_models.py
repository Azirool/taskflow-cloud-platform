from app.models import TaskCreate

def test_task_default_status():
	task = TaskCreate(title="Test Taskflow")

	assert task.status == "pending"


def test_task_default_description():
	task = TaskCreate(title="Test Taskflow")

	assert task.description == ""
