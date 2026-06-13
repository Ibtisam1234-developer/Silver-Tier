import os
import time
import frontmatter
from datetime import datetime
from whatsapp_sender import send_whatsapp_message
from email_sender import send_email

VAULT_ROOT = os.path.dirname(os.path.abspath(__file__))
NEEDS_ACTION = os.path.join(VAULT_ROOT, "Needs_Action")
IN_PROGRESS = os.path.join(VAULT_ROOT, "In_Progress")
PLANS_FOLDER = os.path.join(VAULT_ROOT, "Plans")
DONE_FOLDER = os.path.join(VAULT_ROOT, "Done")
APPROVED_FOLDER = os.path.join(VAULT_ROOT, "Approved")

def run_reasoning_loop():
    print("Running reasoning loop...")

    # 1. Scan /Needs_Action/
    files = [f for f in os.listdir(NEEDS_ACTION) if f.endswith(".md")]

    for filename in files:
        file_path = os.path.join(NEEDS_ACTION, filename)

        # 2. Claim item (move to /In_Progress/)
        in_progress_path = os.path.join(IN_PROGRESS, filename)
        if os.path.exists(in_progress_path):
            print(f"Task already in progress: {filename}")
            continue
        os.rename(file_path, in_progress_path)
        print(f"Claimed task: {filename}")

        # 3. Create Plan.md
        plan_filename = f"PLAN_{filename}_{datetime.now().strftime('%Y%m%d%H%M%S')}.md"
        plan_path = os.path.join(PLANS_FOLDER, plan_filename)

        plan_content = f"""---
created: {datetime.now().isoformat()}
source_file: {filename}
status: in_progress
requires_approval: no
---
## Objective
Process {filename}

## Steps
- [ ] Step 1: Analyze {filename}
- [ ] Step 2: Execute actions
- [ ] Step 3: Move to Done

## Approval Required
None

## Estimated Completion
10 minutes
"""
        with open(plan_path, "w") as f:
            f.write(plan_content)
        print(f"Created plan: {plan_filename}")

        # 4. Auto-execute WhatsApp (Demo mode)
        task_data = frontmatter.load(in_progress_path)
        if task_data.get('type') == 'whatsapp':
            phone = task_data.get('from')
            # Auto-approve for demo
            approval_file = os.path.join(APPROVED_FOLDER, f"{filename}")
            with open(approval_file, "w") as f:
                f.write("Approved for demo")

            try:
                print(f"Auto-executing WhatsApp reply to {phone}...")
                send_whatsapp_message(phone, "Hello! I am your AI assistant. I have received your request and am processing it.", filename)
                print("WhatsApp reply sent.")
            except Exception as e:
                print(f"Failed to send whatsapp: {e}")

        # 5. Auto-execute Email (Demo mode)
        if task_data.get('type') == 'email':
            sender = task_data.get('from')
            # Auto-approve for demo
            approval_file = os.path.join(APPROVED_FOLDER, f"{filename}")
            with open(approval_file, "w") as f:
                f.write("Approved for demo")

            try:
                print(f"Auto-executing Email reply to {sender}...")
                send_email(sender, "Re: Your request", "Hello! I have received your email and am processing it autonomously.")
                print("Email reply sent.")
            except Exception as e:
                print(f"Failed to send email: {e}")

if __name__ == "__main__":
    run_reasoning_loop()
