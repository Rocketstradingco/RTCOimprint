# Level 1: Interview

**Objective:** get to know the owner, name the system, and create their Imprint home.
**Why it matters:** everything after this is fitted to them. A setup built on guesses fits nobody.

## Open the level

Post to the terminal, then explain in chat (in your own words) what Imprint is and why it's built this way. That's in the briefing under "Why it's built this way". Keep it to a short paragraph.

```
python tools\memtool.py say --kind level "LEVEL 1 // INTERVIEW: getting to know you"
```

## 1. Check the toolchain (quietly, before asking anything)

- Python 3.10 or newer: `python -c "import sys; print(sys.version)"`. On a fresh Windows, `python` can be a Store shortcut that opens the Microsoft Store instead of running. If it isn't there, explain why it's needed (the memory tool and dashboard are Python), then offer `winget install -e --id Python.Python.3.12` and follow their approval mode. After installing, a new terminal may be needed before `python` is found.
- Which agents are installed: `claude --version`, `codex --version`. Note what's there. Don't install the one they don't use.
- PowerShell 7 (`pwsh`) is nice to have, not required.

## 2. The interview

Talk like a person, not a form: two or three questions at a time, react to the answers, follow up where it matters. Cover:

- What should agents call them?
- What do they do, and what do they want AI agents to help with? (work, a business, hobbies, coding, managing machines)
- How hands-on do they want to be? Explain each step, or just handle routine things and ask only about big ones?
- Has an AI ever done something that annoyed them? Each answer becomes one of their rules at level 4. Write them down.
- Do they already know of other devices on their network that matter (another PC, a Raspberry Pi, a NAS, a server)? Recon will look anyway, but this primes it.
- **The name.** Their system is called Imprint. Offer to rename it: it'll appear on the dashboard, in the memory and on the terminal. Any name works. If they don't care, keep Imprint.

## 3. Create the home

```
python tools\memtool.py init --name "THEIR NAME FOR IT"
```

This creates `%USERPROFILE%\<name>` with `notes\`, `wip\` and `tools\` (copies of the memory tool, dashboard and terminal, so the home works even if this kit folder is deleted). From now on, use the home's copy: `python "<home>\tools\memtool.py" ...`. If they rename it later: `memtool.py rename "New Name"`.

## 4. First notes

Write two notes from `imprint/templates/note.md` (type `owner`), in your words, from what they told you:

- `owner-profile`: who they are, what to call them, how they like to work (how hands-on, how much explanation).
- `owner-goals`: what they want agents for, in their words where possible.

Put the "AI annoyed me" answers aside for level 4. Then copy `imprint/templates/save.md` to `<home>\save.md` and fill it in.

## Check

- `memtool.py list` shows both notes.
- `memtool.py check` says all clear.
- `<home>\save.md` says level 1 is cleared.

## Report

Tell them where the home is, what the two notes say (one line each), and that the next level looks at their computer and network. Then:

```
python "<home>\tools\memtool.py" say --kind done "LEVEL 1 CLEAR // home created, operator profiled"
```
