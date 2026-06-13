# Skill: Gmail Watcher
## Purpose
Polls Gmail for unread and important messages and creates task files in /Needs_Action/ for processing.
## Input
Gmail API unread and important messages.
## Output
/Needs_Action/EMAIL_<id>.md files containing email metadata and snippet.
## Trigger
Polling every 120 seconds.
## Approval Required
Yes, for replies to new contacts.
## Dependencies
- google-auth
- google-auth-oauthlib
- google-api-python-client
- python-dotenv
## Example Usage
```bash
python gmail_watcher.py
```
## Error Handling
- Logs authentication errors and network timeouts to /Logs/gmail_YYYY-MM-DD.json.
- Retries on transient API errors with exponential backoff.
