# Skill: Email MCP
## Purpose
Provides an interface for sending, drafting, and searching emails while enforcing HITL approval workflows.
## Input
- send_email
- draft_email
- search_emails
- list_emails
## Output
- Sent emails
- Search/List results
- Errors (if approval missing)
## Trigger
Called by Orchestrator or human-initiated actions.
## Approval Required
Yes, always required via verification of existence of a corresponding file in /Approved/.
## Dependencies
- node (for MCP server)
- Email API (e.g., Gmail)
## Example Usage
Configured in ~/.config/claude-code/mcp.json.
```json
{
  "servers": [
    {
      "name": "email",
      "command": "node",
      "args": ["/path/to/email-mcp/index.js"]
    }
  ]
}
```
## Error Handling
- Throws "Approval required" if /Approved/<task_id>.md is missing.
- Implements rate limiting (max 10 emails/hour).
- Logs all actions to /Logs/YYYY-MM-DD.json.
