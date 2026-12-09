# TaskFlow Cloud Platform

A production-style Cloud and DevOps portfolio project demonstrating application development, infrastructure management, automation, security and operational reliability.

## Current Release

**Version:** v0.4.0

**Release:** Application Release Readiness

**Status:** Active development

**Automated Tests:** 33 passing

## Project Overview

TaskFlow provides a REST API for managing tasks using persistent PostgreSQL database storage.

The project demonstrates the progressive development of a cloud-hosted application, incorporating software engineering, Linux administration, infrastructure management, automation, testing, security and operational reliability.

The long-term objective is to deliver a reproducible cloud platform with containerised workloads, automated deployment, infrastructure as code, monitoring and operational recovery capabilities.

## Current Features

### Application Development

- REST API for task management.
- Create, read, update and delete (CRUD) operations.
- Full and partial task updates.
- Request and response validation using Pydantic.
- Interactive API documentation using Swagger UI.
- Appropriate HTTP status codes and error responses.

### Database and Persistent Storage

- Persistent PostgreSQL database storage.
- SQLAlchemy ORM integration.
- Database connection pooling.
- Request-scoped database sessions.
- Database-level constraints and data integrity validation.
- Database connectivity verification.

### Application Reliability

- Centralised configuration using Pydantic Settings.
- Environment-based configuration validation.
- Separate liveness and readiness health checks.
- Application startup and shutdown logging.
- HTTP request logging with processing duration.
- Unique request identifiers for request correlation.
- Database exception handling with HTTP 503 responses.
- Verified database outage handling and service recovery.

### Automation and Testing

- Automated Linux system health checks.
- Automated Python development environment preparation.
- Repeatable bootstrap automation.
- Unit and integration testing.
- Isolated PostgreSQL test database.
- Automatic test data cleanup.
- Automated regression detection.
- 33 passing automated tests.

### Security

- Secure development access through SSH tunnelling.
- Restricted application and database network listeners.
- Environment-based credential management.
- Restricted permissions for sensitive configuration files.
- Separation of development and testing databases.

## Technology Stack

| Technology | Purpose |
|---|---|
| Ubuntu Linux | Development server operating system |
| AWS EC2 | Cloud computing environment |
| Amazon EBS | Persistent instance storage |
| Python | Backend application development |
| FastAPI | REST API framework |
| Uvicorn | ASGI application server |
| Pydantic | Request and response validation |
| Pydantic Settings | Centralised configuration management |
| PostgreSQL | Persistent relational database |
| SQLAlchemy | Database toolkit and ORM |
| Psycopg | PostgreSQL database driver |
| Python Logging | Application and request logging |
| Pytest | Automated testing framework |
| HTTPX | HTTP testing support |
| FastAPI TestClient | API integration testing |
| Bash | Operational and environment automation |
| SSH | Secure remote administration |
| Git and GitHub | Version control and source code management |

## Application Architecture

```text
Developer Workstation
        |
        | Secure SSH Tunnel
        |
+------------------------------------------+
| AWS EC2 — Ubuntu Linux                   |
|                                          |
|  Uvicorn (127.0.0.1:8000)                |
|        |                                 |
|        v                                 |
|  FastAPI Application                     |
|        |                                 |
|        +-- Centralised Configuration     |
|        +-- Request Logging Middleware    |
|        +-- Health Check Endpoints        |
|        +-- Exception Handling            |
|        |                                 |
|        v                                 |
|  Application Services                    |
|        |                                 |
|        v                                 |
|  SQLAlchemy ORM                          |
|        |                                 |
|        v                                 |
|  SQLAlchemy Engine / Psycopg             |
|        |                                 |
|        v                                 |
|  PostgreSQL (127.0.0.1:5432)             |
|        |                                 |
|        v                                 |
|  Persistent EBS Storage                  |
|                                          |
+------------------------------------------+
```

The API and PostgreSQL database currently run on the same EC2 development instance.

Both services listen on loopback network interfaces and are not intended to be directly exposed to the public internet.

Remote development access is provided through SSH tunnelling.

### Testing Architecture

```text
Pytest
   |
   +-- Unit Tests
   |
   +-- Integration Tests
            |
            v
       FastAPI TestClient
            |
            v
       TaskFlow Application
            |
            | Dependency Override
            v
       Test Database Session
            |
            v
       taskflow_test_db
```

Integration tests use a dedicated PostgreSQL test database rather than the development database.

This allows automated testing and test data cleanup without modifying existing development records.

## Project Structure

```text
taskflow-cloud-platform/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   ├── db_models.py
│   ├── health.py
│   ├── logging_config.py
│   ├── main.py
│   ├── models.py
│   └── services.py
├── db/
│   └── 001_create_tasks.sql
├── docs/
├── scripts/
│   ├── bootstrap.sh
│   ├── check_database.py
│   └── system-health-check.sh
├── tests/
│   ├── unit/
│   │   └── test_models.py
│   └── integration/
│       ├── conftest.py
│       ├── test_database.py
│       ├── test_health.py
│       ├── test_logging.py
│       ├── test_setup.py
│       ├── test_tasks.py
│       └── test_validation.py
├── .env.example
├── .env.test.example
├── .gitignore
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

Actual environment configuration files, virtual environments and generated Python cache files are excluded from version control.

## Development Setup

### 1. Install prerequisites

The following instructions assume an Ubuntu Linux environment.

```bash
sudo apt update

sudo apt install -y \
    git \
    python3 \
    python3-venv \
    postgresql \
    postgresql-contrib
```

Verify PostgreSQL availability:

```bash
pg_isready
```

If PostgreSQL is not running:

```bash
sudo systemctl start postgresql
```

### 2. Clone the repository

```bash
git clone https://github.com/Azirool/taskflow-cloud-platform.git

cd taskflow-cloud-platform
```

### 3. Prepare the application environment

Execute the bootstrap automation script:

```bash
./scripts/bootstrap.sh
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

The bootstrap script automatically:

- Checks Python availability.
- Creates or reuses the Python virtual environment.
- Installs application and testing dependencies.
- Creates missing configuration files from example files.
- Preserves existing configuration contents.
- Restricts configuration file permissions to 600.
- Validates installed Python dependencies.

The script is designed to be safely repeatable.

PostgreSQL database provisioning remains a separate operation.

### 4. Provision PostgreSQL databases

The following commands are intended for a new development environment where the application databases and roles do not already exist.

Access PostgreSQL administration:

```bash
sudo -u postgres psql
```

Create the development database role and database:

```sql
CREATE ROLE taskflow_user WITH LOGIN;

\password taskflow_user

CREATE DATABASE taskflow_db OWNER taskflow_user;
```

Create the dedicated testing database role and database:

```sql
CREATE ROLE taskflow_test_user WITH LOGIN;

\password taskflow_test_user

CREATE DATABASE taskflow_test_db OWNER taskflow_test_user;
```

Restrict database connectivity:

```sql
REVOKE CONNECT ON DATABASE taskflow_db FROM PUBLIC;

REVOKE CONNECT ON DATABASE taskflow_test_db FROM PUBLIC;

GRANT CONNECT ON DATABASE taskflow_db TO taskflow_user;

GRANT CONNECT ON DATABASE taskflow_test_db TO taskflow_test_user;

\q
```

Use strong, unique passwords for both database roles.

### 5. Initialise database schemas

Initialise the empty development database:

```bash
psql -h 127.0.0.1 -p 5432 \
    -U taskflow_user \
    -d taskflow_db \
    -W \
    -v ON_ERROR_STOP=1 \
    -f db/001_create_tasks.sql
```

Initialise the empty testing database:

```bash
psql -h 127.0.0.1 -p 5432 \
    -U taskflow_test_user \
    -d taskflow_test_db \
    -W \
    -v ON_ERROR_STOP=1 \
    -f db/001_create_tasks.sql
```

These schema initialisation commands are intended for newly created databases. They should not be repeatedly executed against existing schemas.

### 6. Configure environment variables

The bootstrap script creates the following files if they do not already exist:

- `.env`
- `.env.test`

Configure the development environment:

```bash
nano .env
```

Configure the testing environment:

```bash
nano .env.test
```

Replace the example credentials with the appropriate database credentials.

Verify sensitive file permissions:

```bash
stat -c '%a %n' .env .env.test
```

Expected permissions:

```text
600 .env
600 .env.test
```

Never commit actual environment configuration files or database credentials to version control.

### 7. Verify database connectivity

```bash
python -m scripts.check_database
```

This verifies the development database connection and displays existing task records.

### 8. Start the application

```bash
python -m uvicorn app.main:app \
    --host 127.0.0.1 \
    --port 8000
```

### 9. Verify application availability

From another terminal connected to the development server:

```bash
curl -i http://127.0.0.1:8000/

curl -i http://127.0.0.1:8000/health/live

curl -i http://127.0.0.1:8000/health/ready

curl -i http://127.0.0.1:8000/tasks
```

A healthy application with an available database should return HTTP 200 for these requests.

### 10. Access the application remotely

Create an SSH tunnel from the developer workstation:

```bash
ssh -i <path-to-private-key> \
    -N \
    -L 127.0.0.1:8000:127.0.0.1:8000 \
    -o ExitOnForwardFailure=yes \
    ubuntu@<ec2-public-ip>
```

With the tunnel active, access the application locally:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Application information and version |
| GET | `/health` | Basic application health check |
| GET | `/health/live` | Application liveness check |
| GET | `/health/ready` | Database readiness check |
| GET | `/tasks` | Retrieve all tasks |
| GET | `/tasks/{task_id}` | Retrieve a specific task |
| POST | `/tasks` | Create a task |
| PUT | `/tasks/{task_id}` | Replace task information |
| PATCH | `/tasks/{task_id}` | Partially update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

### Supported Task Statuses

- `pending`
- `in_progress`
- `completed`

### Example API Request

Create a task:

```bash
curl -i -X POST http://127.0.0.1:8000/tasks \
    -H "Content-Type: application/json" \
    -d '{
        "title": "Prepare application deployment",
        "description": "Verify release readiness",
        "status": "pending"
    }'
```

The application generates a unique task ID and stores the record in PostgreSQL.

## Automated Testing

TaskFlow includes an automated testing framework built using Pytest and FastAPI TestClient.

### Testing Capabilities

- Unit testing.
- REST API integration testing.
- CRUD operation verification.
- Request validation testing.
- PostgreSQL persistence verification.
- Database constraint testing.
- Isolated test database verification.
- Automatic test data cleanup.
- Application liveness and readiness testing.
- Simulated database failure testing.
- Request identifier validation.
- Database error response verification.
- Regression detection.

### Test Database Isolation

Development and testing use separate PostgreSQL databases and database roles.

| Environment | Database | Database Role |
|---|---|---|
| Development | taskflow_db | taskflow_user |
| Testing | taskflow_test_db | taskflow_test_user |

The testing framework validates the test database configuration and database identity before executing destructive test data cleanup operations.

Tests are currently designed for sequential execution against the dedicated test database.

### Run Automated Tests

Ensure PostgreSQL is running and both environment configuration files contain valid credentials.

The bootstrap script installs the required testing dependencies.

Execute the complete test suite:

```bash
python -m pytest tests/ -v
```

For a concise test summary:

```bash
python -m pytest tests/ -q
```

Verify the test execution exit code:

```bash
echo $?
```

### Latest Test Results

| Metric | Result |
|---|---|
| Release | v0.4.0 |
| Total tests | 33 |
| Passed | 33 |
| Failed | 0 |
| Warnings | 1 |
| Exit code | 0 |

The existing Starlette HTTPX deprecation warning is non-blocking and remains documented as technical debt.

## Operational Reliability

### Centralised Configuration

Application configuration is managed through Pydantic Settings.

Configuration priority:

1. Operating system environment variables.
2. Values from the `.env` file.
3. Default application settings.

Invalid required configuration values cause application configuration loading to fail early.

Database passwords are represented using SecretStr to reduce accidental disclosure through configuration representations.

### Health Checks

TaskFlow provides separate liveness and readiness endpoints.

| Endpoint | Healthy Database | Database Unavailable |
|---|---|---|
| `/health/live` | HTTP 200 | HTTP 200 |
| `/health/ready` | HTTP 200 | HTTP 503 |
| `/tasks` | HTTP 200 | HTTP 503 |

Liveness verifies that the application is running.

Readiness verifies that the application can access PostgreSQL.

Separating these checks allows operational systems to distinguish application availability from dependency availability.

### Application Logging

Application logs include:

- Application startup and shutdown events.
- HTTP request methods and paths.
- HTTP response status codes.
- Request processing duration.
- Unique request identifiers.
- Database health check warnings.
- Database operation errors.

Logs are written to standard output to support future containerisation and centralised log collection.

### Request Correlation

The application generates a UUID version 4 request identifier for each request.

The identifier is included in the `X-Request-ID` response header for normal and handled error responses.

Request identifiers allow engineers to correlate client responses with application logs during troubleshooting.

### Database Failure Handling

Handled database OperationalError exceptions return HTTP 503 with a generic error message and request identifier.

Internal database exception details are not included in the custom database error response.

Database outage testing verified that:

- Application liveness remains available.
- Database readiness reports failure.
- Database-dependent requests return HTTP 503.
- Application logs identify database failures.
- Application readiness recovers after PostgreSQL is restored.
- Existing database records remain intact.

### Linux System Health Checks

Execute the operational health check script:

```bash
./scripts/system-health-check.sh
```

The script provides basic system health information, root filesystem utilisation checks and SSH service status.

## Security Considerations

- Database credentials are configured outside application source code.
- Actual environment configuration files are excluded from Git.
- Sensitive configuration files use permissions of 600.
- Application and database services listen on loopback interfaces.
- Development access is provided through SSH tunnelling.
- Development and testing use separate database roles.
- Database connection permissions are restricted.
- SQLAlchemy supports parameterised database operations.
- Application input is validated using Pydantic.
- Database constraints provide an additional data integrity layer.
- Handled database errors return generic client-facing messages.
- Request logging does not intentionally include database credentials or request bodies.

## Release Validation

The v0.4.0 development milestone includes verification of:

- Python and Bash syntax.
- Python dependency consistency.
- Database connectivity.
- REST API functionality.
- Persistent database storage.
- Centralised configuration validation.
- Application liveness and readiness.
- Database outage handling and recovery.
- Request logging and request correlation.
- Automated environment preparation.
- Configuration file preservation.
- Fresh Python environment preparation.
- Development database integrity.
- Automated regression testing.

## Current Limitations

- Single-instance development architecture.
- Manual application startup and deployment.
- Manual PostgreSQL provisioning.
- No automated database migration framework.
- No application authentication or authorisation.
- No automated database backups.
- No automated CI/CD pipeline.
- No centralised log collection or monitoring.
- Development database role owns the database.
- Automated tests are designed for sequential execution.
- Automated tests do not directly verify all log message contents.
- Unexpected application exceptions require further error sanitisation.
- Database OperationalError exceptions are broadly classified as service unavailable.
- Starlette HTTPX compatibility warning requires further investigation.

This project is a production-style engineering demonstration and is not currently intended for public production workloads.

## Project Roadmap

### Completed

- Linux server administration and system inventory.
- Secure remote server access.
- Linux service management and troubleshooting.
- Bash operational automation.
- REST API development.
- PostgreSQL database integration.
- Persistent application storage.
- Automated unit and integration testing.
- Centralised application configuration.
- Application health checks.
- Application logging and error handling.
- Automated development environment preparation.

### Planned

- Docker containerisation.
- Docker Compose orchestration.
- Container networking and persistent volumes.
- Reverse proxy configuration.
- Cloud deployment automation.
- CI/CD pipelines.
- Automated release validation and rollback.
- Infrastructure as code using Terraform.
- Centralised monitoring and alerting.
- Database backup and recovery.
- Infrastructure and application security hardening.

## Release History

### v0.4.0 — Application Release Readiness

- Implemented centralised application configuration.
- Added separate liveness and readiness health checks.
- Implemented application lifecycle and request logging.
- Added unique request identifiers for troubleshooting.
- Implemented database exception handling.
- Automated Python environment preparation using Bash.
- Expanded automated test coverage from 25 to 33 tests.
- Verified database outage handling and recovery.

### v0.3.0 — Automated Testing and Regression Prevention

- Implemented Pytest-based automated testing.
- Created a dedicated PostgreSQL testing database.
- Implemented test fixtures and dependency overrides.
- Added CRUD, validation and persistence tests.
- Implemented automatic test data cleanup.
- Verified automated regression detection.
- Achieved 25 passing automated tests.

### v0.2.0 — PostgreSQL Integration and Persistent Data Storage

- Replaced in-memory application storage with PostgreSQL.
- Implemented SQLAlchemy ORM integration.
- Added database connection pooling.
- Implemented request-scoped database sessions.
- Added database schema and integrity constraints.
- Verified data persistence across application restarts.

### v0.1.0 — REST API and Secure Development Access

- Implemented the initial FastAPI application.
- Added task management CRUD endpoints.
- Implemented request and response validation.
- Configured secure development access through SSH tunnelling.
- Verified application connectivity and basic error handling.

## Engineering Documentation

Detailed implementation records are maintained in the `docs/` directory.

| Document | Description |
|---|---|
| [System Inventory](docs/system-inventory.md) | Linux server and infrastructure inventory |
| [Service Incident](docs/ops-002-service-incident.md) | Linux service troubleshooting |
| [System Health Check](docs/system-health-check.md) | Bash operational automation |
| [Network Incident](docs/ops-004-network-incident.md) | Network troubleshooting and secure access |
| [Database Integration](docs/dev-005-database-integration.md) | PostgreSQL integration and persistence |
| [Automated Testing](docs/dev-006-automated-testing.md) | Testing architecture and regression prevention |
| [Application Release Readiness](docs/dev-007-release-readiness.md) | Configuration, health checks, logging and environment automation |

---

TaskFlow Cloud Platform is an ongoing Cloud and DevOps engineering portfolio project focused on reproducibility, automation, security and operational reliability.
