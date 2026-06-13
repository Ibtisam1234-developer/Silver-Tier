import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class Handler(FileSystemEventHandler):
    def on_created(self, event):
        print(f"Created: {event.src_path}")

observer = Observer()
observer.schedule(Handler(), "Vault/DropFolder", recursive=False)
observer.start()
print("Watching...")
try:
    time.sleep(5)
except KeyboardInterrupt:
    observer.stop()
observer.join()
