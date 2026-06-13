from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import os
import json
import time
from datetime import datetime
from dotenv import load_dotenv

# Load env variables
load_dotenv()
DRY_RUN = os.getenv("DRY_RUN", "true").lower() == "true"
VAULT_ROOT = "Vault"
NEEDS_ACTION = os.path.join(VAULT_ROOT, "Needs_Action")
LOGS_FOLDER = os.path.join(VAULT_ROOT, "Logs")
PROCESSED_IDS_FILE = os.path.join(VAULT_ROOT, "processed_gmail_ids.json")

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import os
import json

# ... (rest of your imports and setup)

TOKEN_FILE = os.path.abspath(os.path.join(VAULT_ROOT, 'token.json'))
print(f"DEBUG: Expecting token at {TOKEN_FILE}")

def get_gmail_service():
    creds = None
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, ['https://www.googleapis.com/auth/gmail.readonly'])

    if not creds or not creds.valid:
        client_config = {
            "installed": {
                "client_id": os.getenv("GMAIL_CLIENT_ID"),
                "client_secret": os.getenv("GMAIL_CLIENT_SECRET"),
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://accounts.google.com/o/oauth2/token",
                "redirect_uris": [os.getenv("GMAIL_REDIRECT_URIS", "http://localhost")]
            }
        }
        flow = InstalledAppFlow.from_client_config(
            client_config,
            scopes=['https://www.googleapis.com/auth/gmail.modify']
        )
        creds = flow.run_local_server(port=0)

        # Save the credentials for the next run
        with open(TOKEN_FILE, 'w') as token:
            token.write(creds.to_json())

    return build('gmail', 'v1', credentials=creds)

def create_task_file(email_data):
    filename = f"EMAIL_{email_data['id']}.md"
    filepath = os.path.join(NEEDS_ACTION, filename)
    content = f"""---
type: email
from: {email_data.get('sender', 'unknown')}
subject: {email_data.get('subject', 'no subject')}
received: {email_data.get('received', 'unknown')}
priority: high
status: pending
---
## Email Content
{email_data.get('snippet', '')}
## Suggested Actions
- [ ] Reply to sender
- [ ] Forward to relevant party
- [ ] Archive after processing
"""
    if not DRY_RUN:
        with open(filepath, "w") as f:
            f.write(content)
        print(f"Created task file: {filepath}")
    else:
        print(f"[DRY_RUN] Would have created task file: {filepath}")

def poll_emails():
    print(f"Polling emails... (DRY_RUN={DRY_RUN})")
    try:
        service = get_gmail_service()
        results = service.users().messages().list(userId='me', q='is:unread is:important').execute()
        messages = results.get('messages', [])

        for msg in messages:
            email = service.users().messages().get(userId='me', id=msg['id']).execute()

            # Extract basic info, sanitizing to avoid charmap errors
            headers = email.get('payload', {}).get('headers', [])
            sender = next((h['value'] for h in headers if h['name'] == 'From'), 'unknown')
            subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'no subject')

            # Sanitize for printing
            safe_sender = sender.encode(encoding='ascii', errors='replace').decode('ascii')
            safe_subject = subject.encode(encoding='ascii', errors='replace').decode('ascii')
            print(f"Processing email: {safe_subject} from {safe_sender}")

            email_data = {
                'id': msg['id'],
                'sender': sender,
                'subject': subject,
                'snippet': email.get('snippet', ''),
                'received': email.get('internalDate', '')
            }

            create_task_file(email_data)

            # Mark as read to avoid duplicate processing
            if not DRY_RUN:
                service.users().messages().batchModify(
                    userId='me',
                    body={'ids': [msg['id']], 'removeLabelIds': ['UNREAD']}
                ).execute()
                print(f"Marked email {msg['id']} as read.")

    except Exception as e:
        # Sanitize exception message for printing
        safe_e = str(e).encode(encoding='ascii', errors='replace').decode('ascii')
        print(f"Error polling emails: {safe_e}")

if __name__ == "__main__":
    poll_emails()
