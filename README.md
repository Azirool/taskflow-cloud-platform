# TaskFlow Cloud Platform

A production-style Cloud and DevOps portfolio project demonstrating application development, infrastructure management, automation, security and operational reliability.

## Current Release

**Version:** v0.4.0

**Release:** PostgreSQL Integration and Persistent Data Storage

## Project Overview

TaskFlow provides a REST API for managing tasks. The project is progressively evolving into a cloud-hosted platform with automated deployment, infrastructure as code, monitoring and operational recovery capabilities.

## Current Features

- REST API for task management
- Create, read, update and delete operations
- Request and response validation
- Persistent PostgreSQL database storage
- SQLAlchemy ORM integration
- Database connection pooling
- Request-scoped database sessions
- Environment-based application configuration
- Application health endpoint
- Database connectivity testing
- Secure development access through SSH tunnelling
- Automated Linux system health checks

## Technology Stack

| Technology | Purpose |
|---|---|
| Ubuntu Linux | Development server operating system |
| AWS EC2 | Cloud computing environment |
| Python | Backend application development |
| FastAPI | REST API framework |
| Pydantic | Data validation |
| PostgreSQL | Persistent relational database |
| SQLAlchemy | Database toolkit and ORM |
| Psycopg | PostgreSQL database driver |
| Bash | Operational automation |
| Git and GitHub | Version control |

### Application Reliability and Operational Readiness

- Centralised application configuration using Pydantic Settings.
- Environment-based configuration validation.
- Separate liveness and readiness health checks.
- Application lifecycle and HTTP request logging.
- Unique request identifiers for troubleshooting.
- Database failure handling with HTTP 503 responses.
- Automated development environment preparation.
- 33 automated unit and integration tests.

## Application Architecture

```text
Client
  |
  | HTTP request
  v
FastAPI
  |
  v
Application Services
  |
  v
SQLAlchemy ORM
  |
  v
SQLAlchemy Engine / Psycopg
  |
  v
PostgreSQL Database
  |
  v
Persistent Disk Storage
```

The API and database run on the same EC2 development instance. Both services use loopback network interfaces and are not intended to be directly exposed to the public internet.

## Project Structure

```text
taskflow-cloud-platform/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── services.py
│   ├── database.py
│   └── db_models.py
├── db/
│   └── 001_create_tasks.sql
├── docs/
├── scripts/
│   ├── system-health-check.sh
│   └── check_database.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Development Setup

### 1. Clone the repository

```bash
git clone https://github.com/Azirool/taskflow-cloud-platform.git
cd taskflow-cloud-platform
```

### 2. Prepare the Python environment

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 3. Install PostgreSQL

On Ubuntu:

```bash
sudo apt update
sudo apt install postgresql postgresql-contrib -y
```

### 4. Configure the database

For a new development environment:

```bash
sudo -u postgres psql
```

Execute:

```sql
CREATE ROLE taskflow_user WITH LOGIN;
\password taskflow_user
CREATE DATABASE taskflow_db OWNER taskflow_user;
\q
```

Use a strong, unique database password.

Initialize the empty database:

```bash
psql -h 127.0.0.1 -p 5432 \
  -U taskflow_user \
  -d taskflow_db \
  -W \
  -v ON_ERROR_STOP=1 \
  -f db/001_create_tasks.sql
```

### 5. Configure environment variables

```bash
cp .env.example .env
chmod 600 .env
nano .env
```

Update the configuration with the correct database credentials.

Never commit the actual `.env` file to version control.

### 6. Verify database connectivity

```bash
python -m scripts.check_database
```

### 7. Start the application

```bash
python -m uvicorn app.main:app \
  --host 127.0.0.1 \
  --port 8000
```

### 8. Verify application availability

```bash
curl -i http://127.0.0.1:8000/health
curl -i http://127.0.0.1:8000/tasks
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Application information |
| GET | /health | Application liveness |
| GET | /tasks | Retrieve all tasks |
| GET | /tasks/{task_id} | Retrieve a specific task |
| POST | /tasks | Create a task |
| PUT | /tasks/{task_id} | Replace task information |
| PATCH | /tasks/{task_id} | Partially update a task |
| DELETE | /tasks/{task_id} | Delete a task |

Interactive API documentation is available at `/docs`.

## Security Considerations

- Database credentials are configured outside application source code.
- Actual environment configuration is excluded from version control.
- Database and API services use loopback network interfaces.
- Development access is provided through SSH tunnelling.
- SQLAlchemy manages database query parameterisation.
- Application input is validated using Pydantic.
- Database constraints provide an additional data integrity layer.

## Release Validation

Manual acceptance testing for v0.2.0 covers:

- Database connectivity
- All CRUD operations
- Direct database verification
- Application restart and recovery
- Data persistence across application restarts
- Invalid input rejection
- Missing resource handling

## Current Limitations

- Single-instance development architecture
- Manual application startup and recovery
- No application authentication or authorization
- No automated database backups
- No automated database migration framework
- Health endpoint verifies application liveness only
- Development database role owns the database
- No automated CI/CD pipeline yet
- No comprehensive automated test suite

This release is a development milestone and is not intended for public production workloads.

## Planned Improvements

- Automated application testing
- Docker containerization
- Docker Compose orchestration
- Reverse proxy configuration
- Cloud deployment automation
- CI/CD pipelines
- Infrastructure as code
- Monitoring and alerting
- Database backup and recovery
- Security hardening

## Automated Testing

TaskFlow includes an automated testing framework built with Pytest and FastAPI TestClient.

## Automated Environment Setup

### Prerequisites

- Linux environment
- Python 3 and Python venv support
- PostgreSQL
- Git
- Existing development and testing databases with the required schema

### Prepare the environment

```bash
git clone https://github.com/Azirool/taskflow-cloud-platform.git
cd taskflow-cloud-platform

./scripts/bootstrap.sh
source .venv/bin/activate
```

Configure the database credentials in `.env` and `.env.test`.

The bootstrap script creates missing configuration files from example files and preserves existing configuration contents.

PostgreSQL databases, database users and schemas must be provisioned separately.

### Start the application

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

### Verify application health

```bash
curl http://127.0.0.1:8000/health/live
curl http://127.0.0.1:8000/health/ready
```

### Run automated tests

```bash
python -m pytest tests/ -q
```

Expected result: 33 passing tests.

### Verify database connectivity

```bash
python -m scripts.check_database
```

### Testing Capabilities

- Unit testing
- REST API integration testing
- Input validation testing
- PostgreSQL persistence verification
- Database constraint testing
- Isolated test database
- Automatic test data cleanup
- Regression detection

### Test Results

25 automated tests passed in the v0.3.0 release verification.

### Run Tests

Install development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Configure the dedicated PostgreSQL test database using `.env.test.example` and apply `db/001_create_tasks.sql` to the test database.

Execute:

```bash
python -m pytest tests/ -v
```

For a concise test summary:

```bash
python -m pytest tests/ -q
```

See [Automated Testing Documentation](docs/dev-006-automated-testing.md) for implementation details, regression simulation results and known limitations.

### v0.4.0 — Application Release Readiness

- Implemented centralised application configuration.
- Added liveness and readiness health checks.
- Implemented application logging and request correlation.
- Added database exception handling.
- Automated Python environment preparation using Bash.
- Expanded automated test coverage from 25 to 33 tests.
- Verified database outage handling and recovery.

Development release; combined practical phase assessment pending.
