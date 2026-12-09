
from uuid import UUID

from sqlalchemy.exc import OperationalError


def test_request_id_header(client):
    response = client.get("/health/live")

    assert response.status_code == 200

    request_id = response.headers["X-Request-ID"]

    assert UUID(request_id).version == 4


def test_request_ids_are_unique(client):
    first = client.get("/health/live")
    second = client.get("/health/live")

    assert first.status_code == 200
    assert second.status_code == 200

    assert (
        first.headers["X-Request-ID"]
        != second.headers["X-Request-ID"]
    )


def test_database_error_response(client, monkeypatch):
    def failing_list_tasks(db):
        raise OperationalError(
            "SELECT tasks",
            {},
            Exception("Simulated database failure"),
        )

    monkeypatch.setattr(
        "app.services.list_tasks",
        failing_list_tasks,
    )

    response = client.get("/tasks")

    assert response.status_code == 503

    assert (
        response.json()["detail"]
        == "Database operation unavailable"
    )

    assert (
        response.json()["request_id"]
        == response.headers["X-Request-ID"]
    )

    assert "Simulated database failure" not in response.text

def test_request_id_on_not_found(client):
	response = client.get("/tasks/999999")

	assert response.status_code == 404

	assert response.json()["detail"] == "Task not found"

	request_id = response.headers["X-Request-ID"]
	
	assert UUID(request_id).version == 4
