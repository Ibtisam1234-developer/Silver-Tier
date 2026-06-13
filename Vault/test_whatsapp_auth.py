import os
import httpx
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("WHATSAPP_ACCESS_TOKEN")
PHONE_ID = os.getenv("WHATSAPP_PHONE_NUMBER_ID")

if not TOKEN or not PHONE_ID:
    print("Error: TOKEN or PHONE_ID missing in .env")
    exit(1)

url = f"https://graph.facebook.com/v19.0/{PHONE_ID}"
headers = {"Authorization": f"Bearer {TOKEN}"}

try:
    with httpx.Client() as client:
        response = client.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            print("[PASS] WhatsApp Credentials Verified Successfully!")
            print(f"   Business Name: {data.get('name', 'N/A')}")
            print(f"   Phone Number: {data.get('display_phone_number', 'N/A')}")
        else:
            print(f"[FAIL] Verification Failed. Status Code: {response.status_code}")
            print(f"   Response: {response.text}")
except Exception as e:
    print(f"[FAIL] Connection error: {e}")
