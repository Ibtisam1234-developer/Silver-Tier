import os
import subprocess
import time
import json
import signal
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Simplified Orchestrator for Silver Tier
VAULT_ROOT = "Vault"
# Change PID location to a directory that exists on Windows within the project
PID_DIR = os.path.join(VAULT_ROOT, "tmp_pids")
os.makedirs(PID_DIR, exist_ok=True)

PROCESSES = {
    "gmail_watcher": ["python", "Vault/gmail_watcher.py"],
    "filesystem_watcher": ["python", "Vault/filesystem_watcher.py"],
    "whatsapp_webhook": ["uvicorn", "Vault.whatsapp_webhook:app", "--port", "8000"]
}
PIDS = {}

def start_processes():
    for name, cmd in PROCESSES.items():
        try:
            p = subprocess.Popen(cmd)
            PIDS[name] = p.pid
            # Use project-relative path for PIDs instead of /tmp/
            pid_file = os.path.join(PID_DIR, f"{name}.pid")
            with open(pid_file, "w") as f:
                f.write(str(p.pid))
            print(f"Started {name} (PID: {p.pid})")
        except Exception as e:
            print(f"Failed to start {name}: {e}")

def stop_processes(signum, frame):
    print("Shutting down processes...")
    for name, pid in PIDS.items():
        try:
            os.kill(pid, signal.SIGTERM)
        except:
            pass
    exit(0)

# Folder Watcher to trigger reasoning loop
class OrchestratorHandler(FileSystemEventHandler):
    def on_created(self, event):
        print(f"DEBUG: Watcher event detected: {event.src_path}")
        if "Needs_Action" in event.src_path:
            print(f"New task detected: {event.src_path}")
            subprocess.run(["python", "Vault/reasoning_loop.py"])
        else:
            print(f"DEBUG: Event not in Needs_Action: {event.src_path}")

if __name__ == "__main__":
    signal.signal(signal.SIGINT, stop_processes)
    signal.signal(signal.SIGTERM, stop_processes)

    start_processes()

    observer = Observer()
    observer.schedule(OrchestratorHandler(), os.path.join(VAULT_ROOT, "Needs_Action"), recursive=False)
    observer.start()

    try:
        while True:
            # Heartbeat
            with open(os.path.join(VAULT_ROOT, "system_status.json"), "w") as f:
                json.dump({"last_heartbeat": datetime.now().isoformat()}, f)
            time.sleep(60)
    except KeyboardInterrupt:
        stop_processes(None, None)
