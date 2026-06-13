import os
import json
from datetime import datetime
from fastapi import FastAPI, Request, HTTPException
from dotenv import load_dotenv
import uvicorn

load_dotenv()
app = FastAPI()

WHATSAPP_VERIFY_TOKEN = os.getenv("WHATSAPP_VERIFY_TOKEN")
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VAULT_ROOT = os.path.abspath(os.path.join(BASE_DIR, '..', 'Vault'))
NEEDS_ACTION = os.path.join(VAULT_ROOT, "Needs_Action")
LOGS_FOLDER = os.path.join(VAULT_ROOT, "Logs")

@app.get("/webhook")
async def verify(request: Request):
    mode = request.query_params.get("hub.mode")
    token = request.query_params.get("hub.verify_token")
    challenge = request.query_params.get("hub.challenge")

    if mode == "subscribe" and token == WHATSAPP_VERIFY_TOKEN:
        return int(challenge)
    raise HTTPException(status_code=403, detail="Verification failed")

@app.post("/webhook")
async def handle_message(request: Request):
    print("DEBUG: Received POST request at /webhook")
    os.makedirs(LOGS_FOLDER, exist_ok=True)
    debug_log = os.path.join(LOGS_FOLDER, "whatsapp_debug.json")

    try:
        data = await request.json()
        print(f"DEBUG: Received Data: {json.dumps(data)}")

        with open(debug_log, "a") as f:
            f.write(f"\n--- New Request {datetime.now().isoformat()} ---\n")
            f.write(f"Payload: {json.dumps(data)}\n")

        # Basic parsing
        # Meta payload structure: entry -> changes -> value -> messages
        if "entry" in data:
            for entry in data["entry"]:
                for change in entry.get("changes", []):
                    value = change.get("value", {})
                    if "messages" in value:
                        for message in value["messages"]:
                            sender = message.get("from")
                            text = message.get("text", {}).get("body", "")
                            timestamp = datetime.now().isoformat()

                            # REMOVED KEYWORD FILTER: Creating task for ALL messages
                            print(f"DEBUG: Creating task for message: {text}")

                            filename = f"WHATSAPP_{datetime.now().strftime('%Y%m%d%H%M%S')}.md"
                            filepath = os.path.join(NEEDS_ACTION, filename)

                            content = f"""---
type: whatsapp
from: {sender}
message_preview: {text[:200]}
received: {timestamp}
status: pending
---
## Message
{text}
## Suggested Actions
- [ ] Reply to sender
- [ ] Create invoice if requested
- [ ] Escalate if urgent
"""
                            with open(filepath, "w") as f:
                                f.write(content)
                            print(f"DEBUG: Created task file: {filepath}")

    except Exception as e:
        print(f"Error parsing message: {e}")
        with open(debug_log, "a") as f:
            f.write(f"Error: {str(e)}\n")

    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
