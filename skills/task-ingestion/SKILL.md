---
name: task-ingestion
description: Handles ingestion of tasks from raw sources (emails, messages, file drops) into the Obsidian vault's `/Needs_Action` folder. Use this whenever the user wants to create a new task from an external input, or when processing raw input files found in `/Inbox` or similar locations.
---

## Objective
Normalize unstructured task input into structured, actionable Markdown files within the Obsidian vault to ensure the AI employee can plan and execute work effectively.

## Instructions
1.  **Analyze Input**: Accept raw text or file paths.
2.  **Extract Data**: Parse for:
    - **Title**: Brief summary.
    - **Description**: Detailed context.
    - **Source**: Where it came from (e.g., Gmail, WhatsApp, User).
    - **Priority**: Based on keywords (e.g., 'urgent', 'asap').
    - **Created At**: Current ISO timestamp.
3.  **Validate**:
    - If info is missing (e.g., deadline, clear owner), **Ask** the user before acting.
4.  **Create Artifact**:
    - Write a file to `/Needs_Action/TASK_[timestamp]_[slug].md`.
    - Use the YAML frontmatter schema (see below).
5.  **Report**: Confirm the task has been created and logged in the Dashboard.

## Task Schema
---
type: task
title: [Title]
source: [Source]
priority: [low|medium|high|urgent]
status: pending
created: [ISO Timestamp]
---
## Description
[Detailed description]

## Suggested Actions
- [ ] [Action 1]
