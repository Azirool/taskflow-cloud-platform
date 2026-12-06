# DEV-006 — Automated Application Testing and Regression Prevention

## Objective

Implement a repeatable automated testing framework for TaskFlow to verify application behaviour, REST API operations, input validation, PostgreSQL persistence and database integrity.

## Implementation

- Pytest testing framework
- FastAPI TestClient
- Dedicated PostgreSQL test database and database role
- Environment-specific database configuration
- Reusable Pytest fixtures
- FastAPI database dependency overrides
- Automatic database cleanup before and after tests
- Database identity safety checks
- Automated regression detection

## Testing Architecture

```text
Pytest
  |
  +-- Unit Tests
  |     |
  |     +-- Pydantic Models
  |
  +-- Integration Tests
        |
        +-- FastAPI TestClient
        |     |
        |     +-- FastAPI Application
        |           |
        |           +-- Dependency Override
        |                 |
        |                 +-- SQLAlchemy
        |                       |
        |                       +-- PostgreSQL Test DB
        |
        +-- Direct Database Verification
              |
              +-- PostgreSQL Test DB
```

## Database Isolation

The application and automated tests use separate PostgreSQL databases and database roles.

| Environment | Database | Database Role |
|---|---|---|
| Development | taskflow_db | taskflow_user |
| Testing | taskflow_test_db | taskflow_test_user |

Database configuration and actual connection identity are validated before destructive test cleanup operations are permitted.

Test records are removed before and after tests to ensure repeatability. The cleanup-based testing architecture is intended for sequential execution.

## Automated Test Results

| Test Category | Tests | Passed |
|---|---:|---:|
| Unit tests | 2 | 2 |
| Integration setup | 4 | 4 |
| REST API operations | 9 | 9 |
| Input validation | 7 | 7 |
| Database integrity and persistence | 3 | 3 |
| Total | 25 | 25 |

Final execution time: 1.59 seconds.

Pytest exit code: 0.

## Regression Simulation

An intentional defect was introduced by changing the default task status from pending to completed.

Results:

- Python syntax validation passed.
- The targeted unit test detected the incorrect default status.
- Pytest returned exit code 1.
- The original application code was restored.
- File comparison confirmed successful restoration.
- All 25 automated tests passed again.
- Pytest returned exit code 0.
- The original development database record remained intact.

This demonstrates how automated tests can serve as a quality gate in a future CI/CD pipeline.

## Troubleshooting

| Issue | Resolution |
|---|---|
| Incorrect database username | Corrected test configuration validation |
| Incorrect database name | Corrected database identity validation |
| Inconsistent connection variable name | Corrected Python variable declaration |
| Empty string used instead of NULL | Used Python None for SQL NULL |
| Incorrect exception handling scope | Corrected indentation of database verification |

## Known Limitations and Future Improvements

- Starlette TestClient reports an HTTPX deprecation warning. Investigate compatible dependencies before upgrading.
- PostgreSQL currently rejects NULL titles but permits empty strings. Consider an additional database CHECK constraint.
- Parallel test execution is not currently supported by the shared cleanup-based test database.
- The persistence test verifies committed records through a separate database connection, not database restart recovery.
- Automated testing is currently executed manually. CI/CD integration is planned for a future release.

## Running Tests

Install development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Provision the dedicated test database and role, apply the database schema and configure .env.test using .env.test.example.

Run the complete test suite:

```bash
python -m pytest tests/ -v
```

## Acceptance Result

PASS — All 25 automated tests passed. Regression detection, application recovery and development database preservation were successfully verified.
