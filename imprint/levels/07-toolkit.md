# Level 7: Toolkit

**Summary:** three small tools that come from running a bigger system, where each one fixed a problem that kept coming back. A secret store, so passwords never end up in notes. An incident record, so failures are tracked until they're fixed and then turned into lessons. And recall, so the reason behind a decision can be found again instead of re-argued. All three are part of `memtool.py`, with nothing extra to install.

```
memtool.py say --kind level --hold 0 "LEVEL 7 // TOOLKIT: secrets, incidents, recall"
```

## 1. Secret store

**Why:** sooner or later an agent needs a password or API key. Pasted into chat, it ends up in transcripts. Written into a note, it's loaded into every session. The store keeps each secret encrypted with Windows' own per-user protection (DPAPI): only this Windows account, on this PC, can read it back.

```
memtool.py secret set NAME --prompt      # the owner types the value, unseen, in their own terminal
memtool.py secret list                   # names only
memtool.py secret get NAME               # prints the value, for piping into a command
memtool.py secret del NAME
```

- `--prompt` needs a real terminal, so ask the owner to run that line themselves (in Claude Code they can type `! ` before a command). Alternatively, pipe a value in: `... | memtool.py secret set NAME`.
- Names: lowercase with hyphens, `<what>-<kind>` (for example `router-admin-password`).
- Use a secret without showing it: `$env:TOKEN = python "<home>\tools\memtool.py" secret get NAME`, then refer to `$env:TOKEN`. Never echo a value back to the owner, and never write one into a note. A note may say *which* secret something uses, by name.
- The encrypted files live in `<home>\secrets\`. Copied to another PC or user account, they can't be decrypted. That's the point, and it also means a reinstall of Windows loses them. Tell the owner to keep important passwords in their own password manager too.

Demo it: store a harmless test value, `list` it, `del` it.

## 2. Incident record

**Why:** when something breaks, the fix often happens mid-task and the lesson is lost. The next agent hits the same wall. An incident stays open, visible at startup and on the dashboard, until it's fixed, and closing it asks for the fix.

```
memtool.py incident open "Backup drive not found" --where "this PC"
memtool.py incident list                     # open ones (--all for history)
memtool.py incident close 1 --fix "drive letter changed after a USB move; pinned it to B:"
```

- Open one when something the owner relies on fails, and the fix isn't done in the same breath.
- When a fix teaches something lasting ("the backup drive letter changes after a USB move"), also write it as a `rule` or `fact` note. The incident is the event; the note is the lesson.
- A machine marked `always_on: false` being off isn't an incident.

## 3. Recall

**Why:** the reason behind a rule or decision usually lives in an old conversation, not in a note. Recall searches the Claude Code and Codex session transcripts already on this PC, so a later agent can find the why instead of guessing it, or asking the owner to explain it again.

```
memtool.py recall dashboard port why
```

Every word has to appear in the same message, and the newest sessions come first. It's read-only and never leaves the PC. Transcripts get cleaned up over time (Claude Code deletes old ones after about 30 days by default), so anything worth keeping belongs in a note.

Demo it: recall something said earlier in this setup.

## New rules at this level

Both come from the kind of failure the incident record tracks: data lost because a copy only looked finished, and jobs that died while everyone waited for a notification. Read each one, adjust the wording to fit this owner, mention it to them in a line, then add it:

```
memtool.py add imprint\starter-notes\verify-before-deleting.md imprint\starter-notes\check-long-jobs-directly.md
```

## Check

- A test secret went through set, list and del.
- `memtool.py incident list` works (open one test incident, close it with a fix).
- `memtool.py recall` found something from this setup.

## Report

Teach, don't just report (briefing rule 2): what you built, where it lives, why it's there and what it does for them, at the depth they chose. Then:

```
memtool.py say --kind done "LEVEL 7 CLEAR // secrets, incidents and recall online"
```
