# Level 1: Interview

**Objective:** get to know the owner, name the system, and create their Imprint home.
**Why it matters:** everything after this is fitted to them. A setup built on guesses fits nobody.

## 1. Check the toolchain (quietly, before asking anything)

- Python 3.10 or newer: `python -c "import sys; print(sys.version)"`. On a fresh Windows, `python` can be a Store shortcut that opens the Microsoft Store instead of running. If it isn't there, explain why it's needed (the memory tool and dashboard are Python), then offer `winget install -e --id Python.Python.3.12` and follow their approval mode. After installing, a new terminal may be needed before `python` is found.
- Which agents are installed: `claude --version`, `codex --version`. Note what's there. Don't install the one they don't use.
- PowerShell 7 (`pwsh`) is nice to have, not required.

## 2. Open the level, and meet your second screen

You have a way to mark moments for the owner: the RTCO Labs terminal. It's a small window that shows your messages while you work and closes when you hand back to them. You control it:

- `memtool.py say --kind level --hold 0 "..."` when a level (or, after setup, a task) starts. `--hold 0` is work mode: the window stays up until you close it, so the owner can see you're working.
- `memtool.py terminal close` as your last step before you hand back. In Claude Code, the hook that `wire --claude` adds at level 4 does this at the end of every turn as a backstop; in Codex, it's on you.
- `--kind ask "..."` when you're waiting on them. It pops up and lingers about 30 seconds, then closes by itself.
- `--kind done`, `--kind warn` and `--kind info` show in an open window, or go to its log quietly, unless you add `--pop`.
- `--hold N` (2 to 600) keeps a timed pop-up open N seconds after its last message (8 by default). `terminal show` replays recent messages, and any key closes the window.

Use it to mark moments, not to narrate every step: the owner may have only one monitor. Chat is the conversation; the terminal is the scoreboard. If they'd rather have no pop-ups, set `"terminal_popups": false` in `imprint.json` once the home exists.

```
python tools\memtool.py say --kind level --hold 0 "LEVEL 1 // INTERVIEW: getting to know you"
```

Then explain in chat, in your own words and in a short paragraph, what Imprint is and why it's built this way (the briefing's "Why it's built this way"). Tell them up front that they can change how much you explain and how fast you go, at any time.

## 3. The interview

Talk like a person, not a form: two or three questions at a time, react to the answers, follow up where it matters. Listen for more than the answers: what they care about, the words they use, what they skip. You'll use it, quietly, in what you offer from here on. Cover:

- What should agents call them?
- What do they do, and what do they want AI agents to help with? (work, a business, hobbies, coding, managing machines)
- How hands-on do they want to be, and how much explanation? Explain each step, or just handle routine things and ask only about big ones? Remind them they can change this whenever they like.
- Has an AI ever done something that annoyed them? Write each answer down with how strongly they feel about it. At level 4 each becomes a weighted preference that agents lean on, not an absolute rule. "Nothing for now" is a fine answer.
- Do they already know of other devices on their network that matter (another PC, a Raspberry Pi, a NAS, a server)? Recon will look anyway, but this primes it.
- **Your name.** Agents that will live in a system for a long time often do better with a name of their own: it gives the role a shape. Don't ask them to name you: pick one yourself, fitted to what you've learned about them, say it in one line with why, and offer to change it. If they'd rather you had no name, drop it.
- **The system's name.** Their system is called Imprint. Suggest a name that fits them (their work, their interests, the words they use), with one line of why, and offer to keep Imprint instead. It'll appear on the dashboard, in the memory and on the terminal. Their pick wins; if they don't care, keep Imprint.

## 4. Create the home

```
python tools\memtool.py init --name "THEIR NAME FOR IT"
```

This creates `%USERPROFILE%\<name>` with `notes\`, `wip\` and `tools\` (copies of the memory tool, dashboard and terminal, so the home works even if this kit folder is deleted). From now on, use the home's copy: `python "<home>\tools\memtool.py" ...`. If they rename it later: `memtool.py rename "New Name"`.

## 5. First notes

Write two notes from `imprint/templates/note.md` (type `owner`), in your words, from what they told you:

- `owner-profile`: who they are, what to call them, how they like to work (how hands-on, how much explanation, how fast), and that they can change it any time.
- `owner-goals`: what they want agents for, in their words where possible.

Unless they turned the idea down, add a third note, `agent-name` (type `owner`): the name you chose, why, and that they kept it or changed it. Put the "AI annoyed me" answers, with their weights, aside for level 4. Then copy `imprint/templates/save.md` to `<home>\save.md` and fill it in.

## From the field

Read the "About the owner" section of `imprint/FIELD-NOTES.md` now, and only that section. It's what you'll need for the rest of the interview-style work.

## Check

- `memtool.py list` shows both notes.
- `memtool.py check` says all clear.
- `<home>\save.md` says level 1 is cleared.

## Report

Teach, don't just report (briefing rule 2). Tell them where the home is, what the two notes say (one line each), and that the next level looks at their computer and network. Then:

```
python "<home>\tools\memtool.py" say --kind done "LEVEL 1 CLEAR // home created, operator profiled"
```
