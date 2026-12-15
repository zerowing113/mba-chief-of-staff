---
name: mba-automation
description: Offer optional schedules for briefings, class prep, recruiting scans, Slack, weekly reviews and memory maintenance.
---

# Optional schedules

Read Memory/Automation.md. No job is active by default. Use Assistant/templates/schedules.md as suggestions. Ask what to enable, when and in which time zone. Explain source access, output folder and usage before enabling. Choose a host-supported scheduler only if present. Confirm it can access the selected workspace and sources when unattended.

Preview the exact job by running its read-only or private draft workflow once if requested. Check for an existing matching job. With the student's specific schedule approval, create or update the job using the host's scheduler. Verify the returned identifier, timezone, enabled state and next run. Save these details. With no scheduler or unattended access, keep a clearly labeled manual prompt and explain the limitation.

Each run starts with AGENTS.md and the selected skill. Resolve relative dates at runtime. Use only previously approved read scope and private destinations. No sends, bookings, calendar edits, sign-ins, submissions or account changes. On blocked sources record the gap and retry point. Do not advance failed checkpoints. Append the last successful run time separately from the last attempt. On pause or cancellation verify platform state before updating the local schedule list.
