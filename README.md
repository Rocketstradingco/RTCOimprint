# RTCOimprint

**Give this link to your AI agent (Claude Code or Codex) and say "set this up". It does the rest.**

RTCOimprint is a setup kit that an AI agent reads and plays through like a game. It builds its owner a personal system called **Imprint**: a memory that's cheap to load, working rules every agent follows, a map of their machines, and a local dashboard. It's fitted to the owner and the hardware they actually have. The agent interviews them, scouts their PC and network with them, installs the core, offers only the extras their setup can use, and explains what it's doing and why as it goes.

From RTCO Labs. Windows edition; a Linux edition is planned.

---

## Agent: start here

The owner gave you this link because they want this set up on their PC. You run all of it: getting the kit, reading it, and installing.

1. **Get the kit.** Clone it with `git clone https://github.com/Rocketstradingco/RTCOimprint "$env:USERPROFILE\RTCOimprint"`. Without git, download `https://github.com/Rocketstradingco/RTCOimprint/archive/refs/heads/main.zip` and unzip it there. If the folder already exists, use it: it may hold a setup in progress.
2. **Read `AGENTS.md` in that folder and follow it.** Run every kit command from that folder, because the paths in the kit are relative to it.
3. Everything in the kit is plain text: read anything before you run it. The owner's approval mode stays as they set it.

---

## What gets built

### Core (always)

1. **Memory.** Small notes, one fact each, in the owner's Imprint home folder. A generated startup file holds the pinned rules plus one line per note, about 3,000 tokens at most. Every session loads it, and details stay one file-read away.
2. **Working rules.** A short set every agent on the PC loads at startup: answer the owner first, don't guess, confirm before anything hard to undo, check your own work, and more. The owner keeps what fits and adds their own.
3. **Work-in-progress lane.** Unfinished work is tracked apart from settled facts, so memory stays trustworthy.
4. **Host map.** The machines and services the owner actually has, found with them during recon.
5. **Dashboard** at `http://localhost:8420`: Claude and Codex usage limits with reset times, this PC's health, which machines and services are up, and the memory's state.
6. **Toolkit (`memtool.py`).** Notes and index, work in progress, an encrypted secret store (so passwords never land in notes), an incident record (what broke, open until fixed), and recall (search past agent sessions for the why behind something).
7. **The RTCO Labs terminal.** A small window that stays up while the agent works, showing what it's on, and closes when the agent hands back to you.

### Optional (only if recon shows the setup can use it, and the owner chooses it)

- **More PCs:** SSH between machines and one shared memory.
- **Always-on box:** a Pi, NAS or server becomes the home for scheduled jobs.
- **Local models:** a capable GPU runs a private local model, sized to what fits.
- **Remote access:** the dashboard and machines reachable from a phone, privately, with no ports opened.

Each optional module explains itself when it's offered. If it isn't offered, it isn't mentioned.

---

## For the owner

**What you need:** Windows 10 or 11, Claude Code or Codex, and Python 3.10+ (the agent offers to install it if it's missing).

**What it touches.** Everything is plain files you can open:
- `%USERPROFILE%\<name>\`: your Imprint home (notes, work in progress, host map, settings, secrets encrypted to your Windows account, copies of the tools).
- `%USERPROFILE%\.imprint-home`: one line saying where the home is.
- `%LOCALAPPDATA%\imprint\`: the terminal's message log.
- A marked block in `%USERPROFILE%\.claude\CLAUDE.md` and/or `%USERPROFILE%\.codex\AGENTS.md`, so your agents load the memory. For Claude Code, also one hook in `%USERPROFILE%\.claude\settings.json` that closes the terminal when the agent finishes a turn. Anything else in those files is left alone.
- Only if you agree: a dashboard start-at-login shortcut, a desktop shortcut, and whatever an optional module installs (each one says how to undo it).

**Privacy.** Your notes, host map and secrets never leave your PC. The usage panel reads the sign-in files Claude Code and Codex already keep on your PC, and asks each vendor for your usage. Each token goes only to the company that issued it. Those usage endpoints aren't officially documented, so that panel may break if a vendor changes them; the rest keeps working. The dashboard listens only on your own PC unless you choose otherwise.

**Remove it.** Ask your agent to remove Imprint, or by hand: run `python "%USERPROFILE%\<name>\tools\memtool.py" wire --off` (removes the memory blocks and the hook), stop the dashboard (`pythonw.exe` in Task Manager) and delete its shortcuts, then delete `%USERPROFILE%\<name>`, `%USERPROFILE%\.imprint-home` and `%LOCALAPPDATA%\imprint`.

---

## Inside the kit

```
AGENTS.md / CLAUDE.md     entry point: standby, then the switch to setup mode
imprint/BRIEFING.md       the game plan, read once the owner says start
imprint/FIELD-NOTES.md    advice from the agent that runs the full-size system, read in pieces
imprint/ARCHITECTURE.md   how the system is built and why (read at the handover)
imprint/levels/           one file per level: objective, why, steps, check, report
imprint/modules/          optional extras, read only when unlocked
imprint/starter-notes/    working rules for agents, written for a newcomer
imprint/templates/        shapes for notes, the save file and the host map
tools/memtool.py          the toolkit (standard-library Python)
tools/dashboard/          the dashboard server and page
tools/terminal/           the RTCO Labs terminal
tests/                    python -m unittest discover -s tests
```

Everything here is meant to be changed: add your own levels, modules and rules.

MIT licensed ([LICENSE](LICENSE)). The RTCO Labs name and logo belong to RTCO Labs.
