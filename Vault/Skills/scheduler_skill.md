# Skill: Scheduler
## Purpose
Manages recurring and one-shot tasks for the agent system.
## Input
Vault/schedule_config.json containing task definitions.
## Output
Windows scheduled tasks (via schtasks.exe).
## Trigger
Manual setup via setup_scheduler.ps1.
## Approval Required
No.
## Example Usage
```powershell
./setup_scheduler.ps1
```
## Error Handling
- Validates schedule_config.json structure.
- Logs setup errors.
