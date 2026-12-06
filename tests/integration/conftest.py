from pathlib import Path

import pytest
from dotenv import dotenv_values
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

from app.main import app
from app.database import get_db

PROJECT_ROOT = Path(__file__).resolve().parents[2]

@pytest.fixture(scope="session")
def test_engine():
	config = dotenv_values(
		PROJECT_ROOT / ".env.test",
		interpolate=False,
	)

	if (
		config.get("DB_NAME") != "taskflow_test_db"
		or config.get("DB_USER") != "taskflow_test_user"
		or config.get("DB_HOST") != "127.0.0.1"
		or config.get("DB_PORT") != "5432"
	):
		raise RuntimeError(
			"Unsafe test database configuration"
		)

	database_url = URL.create(
		drivername="postgresql+psycopg",
		username=config["DB_USER"],
		password=config["DB_PASSWORD"],
		host=config["DB_HOST"],
		port=config["DB_PORT"],
		database=config["DB_NAME"],
	)

	engine = create_engine(
		database_url,
		pool_pre_ping=True,
		pool_size=2,
		max_overflow=2,
	)

	try:
		with engine.connect() as connection:
			database, user = connection.execute(
				text("SELECT current_database(), current_user")
			).one()

			if (
				database != "taskflow_test_db"
				or user != "taskflow_test_user"
			):
				raise RuntimeError(
					"Connected to an unsafe database"
				)
		yield engine
	
	finally:
		engine.dispose()

@pytest.fixture
def clean_database(test_engine):
	with test_engine.begin() as connection:
		connection.execute(
			text("TRUNCATE TABLE tasks RESTART IDENTITY")
		)

	try:
		yield
	
	finally:
		with test_engine.begin() as connection:
			connection.execute(
				text("TRUNCATE TABLE tasks RESTART IDENTITY")
			)

@pytest.fixture
def client(test_engine, clean_database):
	TestSessionLocal = sessionmaker(
		bind=test_engine,
		autoflush=False,
		expire_on_commit=False,
	)

	def override_get_db():
		with TestSessionLocal() as db:
			yield db

	app.dependency_overrides[get_db] = override_get_db

	try:
		with TestClient(app) as test_client:
			yield test_client

	finally:
		app.dependency_overrides.pop(get_db, None)
