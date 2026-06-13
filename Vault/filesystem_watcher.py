import os
import time
import shutil
import json
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from dotenv import load_dotenv

load_dotenv()
DRY_RUN = os.getenv("DRY_RUN", "true").lower() == "true"
VAULT_ROOT = "Vault"
DROP_FOLDER = os.path.join(VAULT_ROOT, "DropFolder")
NEEDS_ACTION = os.path.join(VAULT_ROOT, "Needs_Action")
LOGS_FOLDER = os.path.join(VAULT_ROOT, "Logs")

class DropFolderHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory or event.src_path.endswith((".md", ".tmp")):
            return

        filename = os.path.basename(event.src_path)
        timestamp = datetime.now().isoformat()
        needs_action_path = os.path.join(NEEDS_ACTION, f"FILE_{filename}_{timestamp.replace(':', '-')}.md")

        log_entry = {
            "timestamp": timestamp,
            "action": "file_drop",
            "original_name": filename,
            "target": needs_action_path
        }

        print(f"Detected new file: {filename}. DRY_RUN={DRY_RUN}")

        if not DRY_RUN:
            # Copy file (or move it?) The prompt says "copies to /Needs_Action/"
            shutil.copy2(event.src_path, os.path.join(NEEDS_ACTION, filename))

            # Create companion metadata file
            metadata = f"""---
type: file_drop
original_name: {filename}
size: {os.path.getsize(event.src_path)}
dropped_at: {timestamp}
status: pending
---
New file dropped for processing.
"""
            with open(needs_action_path, "w") as f:
                f.write(metadata)

        # Log to file
        log_file = os.path.join(LOGS_FOLDER, f"filesystem_{datetime.now().strftime('%Y-%m-%d')}.json")
        with open(log_file, "a") as f:
            f.write(json.dumps(log_entry) + "\n")

if __name__ == "__main__":
    observer = Observer()
    handler = DropFolderHandler()
    observer.schedule(handler, DROP_FOLDER, recursive=False)
    observer.start()
    print(f"Monitoring {DROP_FOLDER}...")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
