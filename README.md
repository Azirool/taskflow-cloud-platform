# TaskFlow Cloud Platform

## Project Overview

TaskFlow Cloud Platform is a hands-on Cloud and DevOps engineering project demonstrating the development, deployment, automation, security and operation of a task management application.

The project progressively implements production-style engineering practices within a cost-controlled AWS development environment.

## Current Release — v0.1.0

### Implemented Features

- REST API using Python and FastAPI.
- Task creation, retrieval, replacement, partial updates and deletion.
- Request validation and HTTP error handling.
- Application health endpoint.
- Interactive API documentation using Swagger UI.
- Secure remote access using SSH local port forwarding.
- Linux system health monitoring script.
- Application troubleshooting and recovery procedures.

## Technology Stack

| Technology | Purpose |
|---|---|
| AWS EC2 | Cloud computing environment |
| Ubuntu 24.04 LTS | Linux operating system |
| Python | Backend development |
| FastAPI | REST API framework |
| Uvicorn | Application server |
| Bash | System administration and automation |
| SSH | Secure remote access |
| Git and GitHub | Version control |

## Current Architecture

Windows Workstation → SSH Tunnel → AWS EC2 → Uvicorn → FastAPI → In-Memory Storage

The application listens on the EC2 loopback interface. Remote development access is provided through SSH port forwarding without requiring public exposure of application port 8000.

## Running the Application

Create and activate the Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Start the application:

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Verify application health:

```bash
curl -i http://127.0.0.1:8000/health
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Application information |
| GET | /health | Application health |
| GET | /tasks | List tasks |
| GET | /tasks/{task_id} | Retrieve a task |
| POST | /tasks | Create a task |
| PUT | /tasks/{task_id} | Replace a task |
| PATCH | /tasks/{task_id} | Partially update a task |
| DELETE | /tasks/{task_id} | Delete a task |

## Known Limitations

- Task records are stored in application memory.
- Application restarts result in loss of task records.
- Application recovery currently requires manual intervention.
- Application-level authentication is not yet implemented.
- This release is intended for private development use, not production workloads.

## Planned Improvements

- PostgreSQL database integration.
- Automated application testing.
- Docker containerisation.
- CI/CD pipelines.
- Infrastructure as Code using Terraform.
- Monitoring, alerting and recovery automation.
