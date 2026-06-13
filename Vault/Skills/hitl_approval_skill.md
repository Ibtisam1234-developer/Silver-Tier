# Skill: HITL Approval Workflow
## Purpose
Provides a safety mechanism for sensitive actions by requiring human approval via file movement.
## Input
Action requests in /Pending_Approval/ folder.
## Output
- Movement of files to /Approved/ or /Rejected/.
- Logged actions upon execution.
## Trigger
File creation in /Pending_Approval/ or manual review.
## Approval Required
Yes, strictly required.
## Example Usage
To approve, move file from /Pending_Approval/ to /Approved/.
To reject, move file from /Pending_Approval/ to /Rejected/.
## Error Handling
- Invalid approval format rejected.
- Logs all rejections to /Logs/YYYY-MM-DD.json.
