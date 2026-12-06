
def test_create_task(client):
    # Arrange
    payload = {
        "title": "Deploy TaskFlow",
        "description": "Prepare application deployment",
        "status": "pending",
    }

    # Act
    response = client.post("/tasks", json=payload)

    # Assert
    assert response.status_code == 201

    data = response.json()

    assert data["id"] > 0
    assert data["title"] == payload["title"]
    assert data["description"] == payload["description"]
    assert data["status"] == payload["status"]

def test_list_tasks(client):
	client.post(
		"/tasks",
		json={"title": "First task"},
	)

	client.post(
		"/tasks",
		json={"title": "Second task"},
	)

	response = client.get("/tasks")

	assert response.status_code == 200

	data = response.json()

	assert len(data) == 2
	assert data[0]["title"] == "First task"
	assert data[1]["title"] == "Second task"

def test_get_task(client):
	created = client.post(
		"/tasks",
		json={"title": "Configure monitoring"},
	)

	assert created.status_code == 201

	task_id = created.json()["id"]

	response = client.get(f"/tasks/{task_id}")

	assert response.status_code == 200
	assert response.json()["id"] == task_id
	assert response.json()["title"] == "Configure monitoring"


def test_replace_task(client):
    created = client.post(
        "/tasks",
        json={"title": "Original task"},
    )

    assert created.status_code == 201

    task_id = created.json()["id"]

    payload = {
        "title": "Updated task",
        "description": "Replacement description",
        "status": "completed",
    }

    response = client.put(
        f"/tasks/{task_id}",
        json=payload,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == task_id
    assert data["title"] == payload["title"]
    assert data["description"] == payload["description"]
    assert data["status"] == payload["status"]

    retrieved = client.get(f"/tasks/{task_id}")

    assert retrieved.status_code == 200
    assert retrieved.json() == data


def test_update_task(client):
    created = client.post(
        "/tasks",
        json={
            "title": "Configure CI/CD",
            "description": "Automate deployment",
            "status": "pending",
        },
    )

    assert created.status_code == 201

    task_id = created.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"status": "in_progress"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == task_id
    assert data["status"] == "in_progress"
    assert data["title"] == "Configure CI/CD"
    assert data["description"] == "Automate deployment"

    retrieved = client.get(f"/tasks/{task_id}")

    assert retrieved.status_code == 200
    assert retrieved.json() == data

def test_delete_task(client):
    created = client.post(
        "/tasks",
        json={"title": "Temporary task"},
    )

    assert created.status_code == 201

    task_id = created.json()["id"]

    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 204
    assert response.content == b""

    retrieved = client.get(f"/tasks/{task_id}")

    assert retrieved.status_code == 404

def test_get_nonexistent_task(client):
    response = client.get("/tasks/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"

def test_update_nonexistent_task(client):
    response = client.patch(
        "/tasks/999999",
        json={"status": "completed"},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"

def test_delete_nonexistent_task(client):
    response = client.delete("/tasks/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"

