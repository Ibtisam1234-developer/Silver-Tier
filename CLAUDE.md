# Silver Tier — Claude Code Guide

This repository is the **Silver Tier** build for “Personal AI Employee (Hackathon 0)”.

## Goal
Build an **autonomous AI employee** that can:
- take in tasks (tickets, emails, Slack messages, docs),
- plan work, ask clarifying questions when necessary,
- execute safely (tools, code changes, PRs),
- report status and outcomes with traceable artifacts.

## Non-goals (Silver Tier)
- Fully general agent that can do *any* job.
- Fully hands-off production autonomy without human review.
- Multi-tenant enterprise scale.

## Operating principles
- Prefer **small, verifiable steps** over big leaps.
- Always produce **artifacts**: plans, logs, diffs, PRs, summaries.
- Never exfiltrate secrets; never run destructive commands without explicit approval.
- “Ask vs. Act”: ask when ambiguity affects correctness, privacy, money, or safety.

## Repo layout (intended)
- `apps/` — product surfaces (CLI / web UI).
- `services/` — API, workers, orchestrator.
- `packages/` — shared libs (schemas, tools, prompts).
- `skills/` — reusable skill playbooks for the agent(s).
- `.claude/` — Claude Code configuration and agent roles.

## Suggested stack (change if you prefer)
- TypeScript + Node.js
- SQLite (dev) → Postgres (later)
- Queue: BullMQ or simple DB-backed jobs (Silver tier can start DB-backed)
- UI: Next.js or a minimal React SPA (optional for Silver)

## Quickstart (once code exists)
- Keep a single source of truth for tasks (e.g., `Task` table).
- Build “plan → execute → report” loop with human checkpoints.
- Start with **1 job role** (e.g., “Software Engineer for this repo”).

