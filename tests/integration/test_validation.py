
import pytest


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"title": ""},
        {"title": "x" * 201},
        {"title": "Valid task", "status": "finished"},
        {"title": "Valid task", "description": "x" * 1001},
    ],
)

def test_invalid_task_creation(client, payload):
    response = client.post("/tasks", json=payload)

    assert response.status_code == 422

    retrieved = client.get("/tasks")

    assert retrieved.status_code == 200
    assert retrieved.json() == []


def test_invalid_task_update(client):
    created = client.post(
        "/tasks",
        json={
            "title": "Configure monitoring",
            "status": "pending",
        },
    )

    assert created.status_code == 201

    task_id = created.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"status": "finished"},
    )

    assert response.status_code == 422

    retrieved = client.get(f"/tasks/{task_id}")

    assert retrieved.status_code == 200
    assert retrieved.json() == created.json()


def test_incomplete_task_replacement(client):
    created = client.post(
        "/tasks",
        json={"title": "Original task"},
    )

    assert created.status_code == 201

    task_id = created.json()["id"]

    response = client.put(
        f"/tasks/{task_id}",
        json={"title": "Replacement task"},
    )

    assert response.status_code == 422

    retrieved = client.get(f"/tasks/{task_id}")

    assert retrieved.status_code == 200
    assert retrieved.json() == created.json()
