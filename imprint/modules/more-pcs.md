# Module: More PCs

**Unlocked because** recon found other computers the owner wants agents to work on.
**Objective:** let agents reach the other machines safely, and give every machine the same memory.
**Why it matters:** with several machines, the two classic failures are acting on the wrong one, and each machine slowly drifting into its own version of the truth.

```
memtool.py say --kind level --hold 0 "MODULE // MORE PCS: linking your machines"
```

## 1. Reaching them: SSH with a key

- Windows 10 and 11 include the OpenSSH client. Linux machines and Pis usually run an SSH server. A Windows machine that should accept connections needs the OpenSSH Server optional feature (an admin step: say so, and follow their approval mode).
- Make one key for this PC: `ssh-keygen -t ed25519 -f "$env:USERPROFILE\.ssh\id_ed25519_imprint" -C "imprint"`. The owner decides whether it gets a passphrase. A passphrase is safer; no passphrase lets agents connect without them.
- Put the public key on each machine (`~/.ssh/authorized_keys` on Linux). Add short aliases to `%USERPROFILE%\.ssh\config`, one `Host` block per machine with `HostName`, `User` and `IdentityFile`, so agents can run `ssh nas`, not long commands.
- Test each one with a harmless command (`ssh <alias> hostname`), and add a `check: {"tcp": 22}` for it in hosts.json.
- Don't turn off password login anywhere unless the owner asks. That's their call.

## 2. One memory, many machines

The rule: **one machine is the editing home.** Notes are changed there, and the others get read-only copies.

- The simple route: agents on other machines SSH to the home PC to run `memtool.py` there.
- The synced route, if they want each machine to load memory locally: Syncthing (free, peer-to-peer, no cloud account) shares the home folder to the others. Set the other machines' copies to "Receive Only". On each machine, wire the agents to the local copy (`memtool.py wire`, run on that machine against its synced home). If two machines edit the same note at once, Syncthing keeps both copies as a conflict file, and `check` won't catch that. That's why there's one editing home.

## 3. Rules for this setup

Add the module's rules (adapt them first):

```
memtool.py add imprint\modules\notes\check-which-machine.md imprint\modules\notes\update-everything-that-watches.md
```

Add a `fact` note per important machine (role, OS, how to reach it), each a few lines. hosts.json stays the full map.

From the field: read the "About working with other agents" section of `imprint/FIELD-NOTES.md`.

## Undo

Remove the key lines from each machine's `authorized_keys`, delete the `Host` blocks, and stop Syncthing sharing if it was set up.

## Check and report

Teach, don't just report (briefing rule 2): what this module added, why, and what it does for them, at the depth they chose.

Every machine answers `ssh <alias> hostname`, and the dashboard shows them up.

```
memtool.py say --kind done "MODULE CLEAR // N machines linked"
```
