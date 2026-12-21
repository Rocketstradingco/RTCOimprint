---
name: check-which-machine
description: With several machines, confirm which one you're on (by IP) before acting
type: rule
---

With more than one machine, confirm which machine this session is on before changing anything: check the IP address (`ipconfig` on Windows, `ip -4 -br addr` on Linux) and compare it with the host map. Host names can be misleading.

**Why:** the right command on the wrong machine is the classic multi-machine accident.

**How to apply:** first thing in a session that will change things, and again before anything risky over SSH.
