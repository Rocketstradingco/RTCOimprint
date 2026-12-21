---
name: stop-stale-runs
description: When a fix changes what a running job produces, stop the old runs right away
type: rule
---

If you fix a bug that affects what a running job produces, stop the copies still running the old code right away and restart them on the fixed version. Don't let them finish and redo them later.

**Why:** an old run burns time and produces output that has to be thrown away. Sometimes it overwrites good output.

**How to apply:** after the fix, list what's still running on the old code, stop it, restart it, and say so.
