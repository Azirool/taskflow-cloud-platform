# DEV-005 — PostgreSQL Integration and Persistent Data Storage

## Business Problem

TaskFlow previously stored task records in a Python dictionary. Application restarts resulted in the loss of all stored records.

This behaviour was unsuitable for a reliable task management platform.

## Objective

Replace temporary in-memory storage with persistent PostgreSQL storage while maintaining the existing REST API interface.

## Implementation

- Installed PostgreSQL 16 on the Ubuntu development server.
- Created the taskflow_db database.
- Created the taskflow_user database role.
- Configured local database connectivity.
- Created the tasks table with an identity primary key and validation constraints.
- Installed SQLAlchemy, Psycopg and python-dotenv.
- Implemented environment-based database configuration.
- Implemented SQLAlchemy connection pooling and database sessions.
- Created the TaskRecord ORM model.
- Integrated database sessions with FastAPI dependency injection.
- Replaced in-memory CRUD operations with database-backed operations.
- Created a reusable database connectivity script.
- Added a versioned SQL schema file.

## Incident 1 — Python Syntax Error

**Symptom:** Database connectivity script failed during module import.

**Error:**

```text
SyntaxError: closing parenthesis ')' does not match opening parenthesis '['
```

**Cause:** Mismatched brackets in app/database.py.

**Resolution:** Corrected the Python syntax and reran the connectivity test.

**Verification:** Python successfully authenticated with PostgreSQL and retrieved the existing task record.

**Preventive Action:** Run Python syntax checks before starting the application.

## Incident 2 — Database Session Creation Failure

**Symptom:** GET /tasks returned HTTP 500, while the root and health endpoints returned HTTP 200.

**Error:**

```text
TypeError: Session.__init__() got an unexpected keyword argument 'bin'
```

**Root Cause:** The SQLAlchemy session factory was configured using bin instead of bind.

**Resolution:**

```python
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False,
)
```

The application was restarted and the endpoint was successfully retested.

**Preventive Action:** Include database session creation and API integration in automated application tests.

## Simulated Application Outage

**Scenario:** Uvicorn was intentionally stopped to simulate application unavailability.

**Expected Behaviour:** The REST API becomes unavailable while PostgreSQL continues operating independently.

**Recovery:** Restarted Uvicorn and verified application availability.

**Result:** Existing task records remained available after the application restart, based on the completed manual acceptance tests.

## Release Acceptance Results

| Test | Result |
|---|---|
| Create task | PASS |
| Retrieve task | PASS |
| Partial update | PASS |
| Full update | PASS |
| Direct database verification | PASS |
| Simulated application outage | PASS |
| Database availability during outage | PASS |
| Application recovery | PASS |
| Data persistence after restart | PASS |
| Invalid status rejection | PASS |
| Delete task | PASS |
| Deleted resource returns 404 | PASS |
| Original record remains available | PASS |

Results are based on manual acceptance testing.

## Operational Lessons

- A successful health endpoint does not guarantee that every application dependency is functioning.
- Database engine connectivity and ORM session creation require separate verification.
- Python syntax checks do not detect every runtime error.
- Application logs and tracebacks provide evidence for identifying failures.
- Persistent storage and application availability are separate reliability concerns.
- Troubleshooting should target the affected component rather than restarting unrelated infrastructure.

## Remaining Improvements

- Automated unit and integration tests
- Database-aware readiness checks
- Database migration automation
- Automated application recovery
- Database backups and restoration testing
- Stronger separation of database administration and runtime permissions

## Outcome

TaskFlow v0.2.0 replaces temporary in-memory storage with persistent PostgreSQL storage while maintaining the existing REST API functionality.
