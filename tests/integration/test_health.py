
from sqlalchemy.exc import OperationalError


def test_liveness_endpoint(client):
    response = client.get("/health/live")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_readiness_endpoint(client):
    response = client.get("/health/ready")

    assert response.status_code == 200
    assert response.json()["status"] == "ready"
    assert response.json()["database"] == "available"


def test_readiness_database_unavailable(client, monkeypatch):
    def failing_database_check(db):
        raise OperationalError(
            "SELECT 1",
            {},
            Exception("Simulated database outage"),
        )

    monkeypatch.setattr(
        "app.main.check_database_health",
        failing_database_check,
    )

    response = client.get("/health/ready")

    assert response.status_code == 503
    assert response.json()["detail"] == "Database unavailable"

def test_liveness_during_database_failure(client, monkeypatch):
	def failing_database_check(db):
		raise OperationalError(
			"SELECT 1",
			{},
			Exception("Simulated database live failure"),
		)
	monkeypatch.setattr(
		"app.main.check_database_health",
		failing_database_check,
	)

	response = client.get("/health/live")

	assert response.status_code == 200
	assert response.json()["status"] == "healthy"
