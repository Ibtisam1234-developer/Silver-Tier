# Skill: WhatsApp Watcher
## Purpose
Monitors incoming WhatsApp messages via Meta webhook and creates task files in /Needs_Action/ for processing.
## Input
Incoming WhatsApp messages from Meta webhook.
## Output
/Needs_Action/WHATSAPP_<timestamp>.md files.
## Trigger
Webhook POST request from Meta.
## Approval Required
Yes, for all outgoing messages.
## Dependencies
- fastapi
- uvicorn
- httpx
- python-dotenv
## Example Usage
```bash
uvicorn whatsapp_webhook:app --host 0.0.0.0 --port 8000
```
## Error Handling
- Logs all incoming messages to /Logs/whatsapp_YYYY-MM-DD.json.
- Returns 200 to Meta immediately to acknowledge receipt.
