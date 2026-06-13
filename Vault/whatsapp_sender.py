import os
import json
import httpx
from datetime import datetime
from dotenv import load_dotenv

# Explicitly load from the Vault/.env file
dotenv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env')
print(f"DEBUG: Loading .env from {dotenv_path}")
load_dotenv(dotenv_path=dotenv_path)

ACCESS_TOKEN = os.getenv("WHATSAPP_ACCESS_TOKEN")
PHONE_NUMBER_ID = os.getenv("WHATSAPP_PHONE_NUMBER_ID")
print(f"DEBUG: Loaded TOKEN={ACCESS_TOKEN[:5]}..., PHONE_ID={PHONE_NUMBER_ID}")

DRY_RUN = os.getenv("DRY_RUN", "true").lower() == "true"
VAULT_ROOT = "Vault"
APPROVED_FOLDER = os.path.join(VAULT_ROOT, "Approved")
LOGS_FOLDER = os.path.join(VAULT_ROOT, "Logs")
RATE_LIMIT_FILE = os.path.join(VAULT_ROOT, "rate_limit_state.json")

class ApprovalRequiredError(Exception):
    pass

def check_approval(task_id):
    # Simplified check - assumes naming convention links approval to task
    for f in os.listdir(APPROVED_FOLDER):
        if task_id in f:
            return True
    return False

def update_rate_limit():
    # Implementation of simple rate limiter
    # Needs persistent storage for counts
    pass

def send_whatsapp_message(to_number, message_text, task_id):
    print(f"DEBUG: Checking approval for {task_id}")
    if not check_approval(task_id):
        raise ApprovalRequiredError(f"No approval file found for task {task_id}")

    # FORCE DRY_RUN to False for testing purposes
    DRY_RUN = False
    print(f"DEBUG: Sending message. DRY_RUN={DRY_RUN}, PHONE_ID={PHONE_NUMBER_ID}")

    if DRY_RUN:
        print(f"[DRY_RUN] Would send to {to_number}: {message_text}")
        return {"status": "dry_run"}

    url = f"https://graph.facebook.com/v19.0/{PHONE_NUMBER_ID}/messages"
    headers = {"Authorization": f"Bearer {ACCESS_TOKEN}", "Content-Type": "application/json"}
    payload = {
        "messaging_product": "whatsapp",
        "to": to_number,
        "type": "text",
        "text": {"body": message_text}
    }

    print(f"DEBUG: Request Payload: {json.dumps(payload)}")
    with httpx.Client() as client:
        response = client.post(url, headers=headers, json=payload)
        print(f"DEBUG: API Response Code: {response.status_code}")
        print(f"DEBUG: API Response Content: {response.text}")
        response.raise_for_status()

    log_file = os.path.join(LOGS_FOLDER, f"{datetime.now().strftime('%Y-%m-%d')}.json")
    with open(log_file, "a") as f:
        f.write(json.dumps({"timestamp": datetime.now().isoformat(), "action": "whatsapp_send", "to": to_number, "result": "success"}) + "\n")

    return response.json()
