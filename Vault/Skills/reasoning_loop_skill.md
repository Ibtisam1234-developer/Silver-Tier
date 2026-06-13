# Skill: Reasoning Loop
## Purpose
Automatically processes tasks from /Needs_Action/, plans steps, and manages workflow lifecycle.
## Input
All .md files in /Needs_Action/.
## Output
- Moved files from /Needs_Action/ to /In_Progress/ and then /Done/.
- Created /Plans/PLAN_<item>_<timestamp>.md files.
- Updated /Dashboard.md.
## Trigger
Triggered by Orchestrator on new file detection or scheduled interval.
## Approval Required
Yes, for steps identified as requiring human intervention in the plan.
## Dependencies
- python-frontmatter
## Example Usage
```bash
python orchestrator.py --task summarize_needs_action
```
## Error Handling
- Logs processing errors to /Logs/YYYY-MM-DD.json.
- Skips invalidly formatted task files.
