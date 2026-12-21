---
name: update-everything-that-watches
description: Before stopping, moving or renaming a service, update everything that watches it
type: rule
---

Before stopping, moving or renaming a service or a machine, find everything that watches or depends on it (the host map, the dashboard, scheduled jobs, scripts, notes) and update them in the same session.

**Why:** otherwise the dashboard shows false alarms and scripts fail against an address that no longer exists.

**How to apply:** search the host map, the notes and the scripts for its name and IP before calling the change done.
