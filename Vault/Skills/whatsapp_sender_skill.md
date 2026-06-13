# Skill: WhatsApp Sender
## Purpose
Sends WhatsApp messages via Meta Cloud API after human approval.
## Input
Recipient phone number and message text.
## Output
Sent WhatsApp message.
## Trigger
Manual initiation by orchestrator after verifying approval file in /Approved/.
## Approval Required
Yes, always required.
## Dependencies
- httpx
- python-dotenv
## Example Usage
```python
from whatsapp_sender import send_whatsapp_message
send_whatsapp_message("1234567890", "Hello via WhatsApp!")
```
## Error Handling
- Checks for approval files; raises ApprovalRequiredError if missing.
- Implements rate limiting (max 20 messages/hour).
- Logs all attempts and successes to /Logs/YYYY-MM-DD.json.
