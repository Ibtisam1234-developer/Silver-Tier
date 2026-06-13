# Skill: File System Watcher
## Purpose
Monitors the /DropFolder/ for new files, copies them to /Needs_Action/, and creates companion metadata files for processing.
## Input
New files dropped into /Vault/DropFolder/.
## Output
/Needs_Action/FILE_<original_name>_<timestamp>.md files containing metadata and status.
## Trigger
File system events (created).
## Approval Required
No, automated task creation.
## Dependencies
- watchdog
- python-dotenv
## Example Usage
```bash
python filesystem_watcher.py
```
## Error Handling
- Logs file access errors and write permission issues to /Logs/filesystem_YYYY-MM-DD.json.
