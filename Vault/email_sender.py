import os
import base64
from email.message import EmailMessage
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from dotenv import load_dotenv

# Load env variables from Vault/.env
dotenv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env')
load_dotenv(dotenv_path=dotenv_path)

VAULT_ROOT = os.path.dirname(os.path.abspath(__file__))
TOKEN_FILE = os.path.join(VAULT_ROOT, 'token.json')

def get_gmail_service():
    # Using 'gmail.modify' scope as it's already authorized in token.json
    creds = Credentials.from_authorized_user_file(TOKEN_FILE, ['https://www.googleapis.com/auth/gmail.modify'])
    return build('gmail', 'v1', credentials=creds)

def send_email(to, subject, body):
    service = get_gmail_service()
    message = EmailMessage()
    message.set_content(body)
    message['To'] = to
    message['Subject'] = subject

    # Encode the message as base64url
    encoded_message = base64.urlsafe_b64encode(message.as_bytes()).decode()

    create_message = {'raw': encoded_message}

    try:
        sent_message = service.users().messages().send(userId='me', body=create_message).execute()
        print(f"Email sent successfully. Message ID: {sent_message['id']}")
        return sent_message
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

if __name__ == "__main__":
    # Test sending (replace with a real email address to test)
    # send_email("recipient@example.com", "Test Subject", "This is a test email from the Python script.")
    print("Email sender loaded. Use send_email(to, subject, body) to send emails.")
