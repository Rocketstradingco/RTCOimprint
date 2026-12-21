---
name: verify-before-deleting
description: When moving files, check the copy at the destination before deleting the originals
type: rule
---

When moving files somewhere and the originals will be deleted: copy, then compare file count and total size at the destination, then delete. If anything interrupted things in between (a power cut, a reboot, a dropped connection), check again first.

**Why:** a copy can look finished and still be empty or partial. Data that wasn't flushed to disk disappears in an outage.

**How to apply:** count and size on both sides, then delete. Never delete in the same step as the copy.
