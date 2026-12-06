import pytest
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

def test_task_persisted_in_database(client, test_engine):
    payload = {
        "title": "Verify persistence",
        "description": "Check committed database records",
        "status": "in_progress",
    }

    response = client.post("/tasks", json=payload)

    assert response.status_code == 201

    task_id = response.json()["id"]

    with test_engine.connect() as connection:
        record = connection.execute(
            text(
                """
                SELECT id, title, description, status
                FROM tasks
                WHERE id = :id
                """
            ),
            {"id": task_id},
        ).mappings().one()

    assert record["id"] == task_id
    assert record["title"] == payload["title"]
    assert record["description"] == payload["description"]
    assert record["status"] == payload["status"]


def test_database_rejects_invalid_status(
    test_engine,
    clean_database,
):
    with pytest.raises(IntegrityError):
        with test_engine.begin() as connection:
            connection.execute(
                text(
                    """
                    INSERT INTO tasks (title, status)
                    VALUES (:title, :status)
                    """
                ),
                {
                    "title": "Invalid database record",
                    "status": "finished",
                },
            )

    with test_engine.connect() as connection:
        count = connection.execute(
            text("SELECT COUNT(*) FROM tasks")
        ).scalar_one()

    assert count == 0

def test_database_rejects_null_title(
	test_engine,
	clean_database,
):
	with pytest.raises(IntegrityError):
		with test_engine.begin() as connection:
			connection.execute(
				text(
					"""
					INSERT INTO tasks (title)
					VALUES (:title)
					"""
				),
				{
					"title": None
				},
			)
	
		with test_engine.connect() as connection:
			count = connection.execute(
				text("SELECT COUNT(*) FROM tasks")
			).scalar_one()
	
		assert count == 0
