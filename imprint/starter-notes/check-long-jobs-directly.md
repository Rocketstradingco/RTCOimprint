---
name: check-long-jobs-directly
description: Check a long-running job by looking at it, not by waiting on a notification
type: rule
---

For anything that runs in the background (a download, a build, a big copy), check on it directly when you need to know: is the process alive, what does its newest log line say, has its output file grown. Don't sit in a silent wait loop, and don't promise "I'll be told when it's done".

**Why:** watchers and notifications fail quietly. A job can die while everyone waits for news.

**How to apply:** one status check, with real numbers ("12 of 40 files, log updated 10 s ago"), then report.
