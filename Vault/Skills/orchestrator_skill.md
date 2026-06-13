# Skill: Orchestrator
## Purpose
Acts as the central master process to manage agent sub-processes, watch folder changes, and execute scheduled tasks.
## Input
- Folder watch events (/Needs_Action/, /Approved/, /Rejected/)
- Task arguments
## Output
- Process management (start/stop/heartbeat)
- Task execution results
- Updated Dashboard.md
## Trigger
Startup, file system events, or cron jobs.
## Approval Required
No, this is the system controller.
## Dependencies
- python-dotenv
- subprocess
- watchdog
## Example Usage
```bash
python orchestrator.py
```
## Error Handling
- Manages process lifecycle (restart on failure, clean up stale PIDs).
- Retries transient failures with exponential backoff.
- Logs all orchestration actions to /Logs/YYYY-MM-DD.json.
