
from sqlalchemy import text


def test_database_identity(test_engine):
    with test_engine.connect() as connection:
        database, user = connection.execute(
            text("SELECT current_database(), current_user")
        ).one()

    assert database == "taskflow_test_db"
    assert user == "taskflow_test_user"


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_client_uses_test_database(client, test_engine):
    response = client.post(
        "/tasks",
        json={"title": "Fixture verification"},
    )

    assert response.status_code == 201

    task_id = response.json()["id"]

    with test_engine.connect() as connection:
        title = connection.execute(
            text("SELECT title FROM tasks WHERE id = :id"),
            {"id": task_id},
        ).scalar_one()

    assert title == "Fixture verification"


def test_database_starts_empty(client):
    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.json() == []
