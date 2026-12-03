# OPS-004 — Application and Network Troubleshooting

**Date:** 3 December 2026

**Environment:** TaskFlow Development

## Incident 1 — HTTP 405 Method Not Allowed

**Symptom:** DELETE requests returned HTTP 405.

**Investigation:** Inspected the application source code and registered OpenAPI methods.

**Recovery verification:** DELETE was subsequently registered in the running application's OpenAPI specification.

**Root cause:** Not conclusively established.

## Incident 2 — HTTP 500 Internal Server Error

**Symptom:** DELETE requests returned HTTP 500.

**Root cause:** Case-sensitive function naming mismatch between the API endpoint and application service layer.

**Corrective action:** Renamed delete_Task to delete_task and restarted the application.

**Verification:** DELETE returned HTTP 204, followed by HTTP 404 when retrieving the deleted record.

**Preventive action:** Introduce automated functional testing.

## Incident 3 — SSH Connection Timeout

**Symptom:** Windows could not establish an SSH connection to EC2 on TCP port 22.

**Investigation:** Checked TCP connectivity, EC2 status, public IP address and security group configuration.

**Resolution:** SSH connectivity and local port forwarding were subsequently restored.

**Root cause:** Not conclusively established.

## Incident 4 — Simulated Application Outage

**Symptom:** TaskFlow health endpoint became unreachable after intentionally stopping Uvicorn.

**Investigation:**

- EC2 remained responsive.
- SSH service remained active.
- TCP port 8000 was no longer listening.
- No Uvicorn process was found.

**Root cause:** Intentional termination of the application server process.

**Corrective action:** Restarted Uvicorn.

**Recovery verification:**

- Application listening on 127.0.0.1:8000.
- EC2 health endpoint returned HTTP 200.
- Windows health endpoint returned HTTP 200 through the SSH tunnel.

**Additional finding:** Task records were lost following application restart because the application uses in-memory storage.

## Recommended Improvements

- Automated application testing.
- Persistent database storage.
- Automatic application restart mechanisms.
- Application monitoring and alerting.

## Conclusion

Application functionality and secure remote access were successfully restored and verified. The development environment is ready for database integration.
