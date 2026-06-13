# Skill: LinkedIn Auto-Poster
## Purpose
Handles drafting and publishing LinkedIn posts, ensuring human approval for all content.
## Input
Markdown drafts in /Plans/LinkedIn_Posts/ with status: pending_approval.
## Output
Published posts on LinkedIn, moved draft files to /Done/.
## Trigger
Manual check or scheduled task.
## Approval Required
Yes, always required.
## Dependencies
- httpx
- python-dotenv
## Example Usage
```bash
python linkedin_poster.py --check-queue
```
## Error Handling
- Checks for approval files; skips if missing.
- Implements rate limiting (max 5 posts/day).
- Logs all attempts and successes to /Logs/YYYY-MM-DD.json.
