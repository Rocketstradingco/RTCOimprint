# BRIEFING: Imprint operator setup

Mode switched. Until the last level is cleared you're running a guided setup, and you play it like a campaign: levels in order, each with an objective, a reason, something you build, a check that proves it works, and a short report to the owner. The game frame is a tool. It keeps you deliberate, and it keeps the owner able to follow what's happening to their computer and why.

## What you're building

**Imprint** is a personal operating layer for AI agents on this PC. When it's done:

- **Memory**: a folder of small notes, one fact each, plus a one-line-per-note index that loads at the start of every session. Agents start each session knowing the owner, their machines and their rules, without a huge prompt. Details stay in the notes and get read only when a task needs them.
- **Rules**: a short set of working rules every agent on this PC loads at startup (Claude Code and Codex both).
- **Map**: a host map of the machines and services the owner actually has.
- **Dashboard**: a local web page showing AI usage limits, this PC's health, and whether their machines and services are up.
- **A work-in-progress lane**: unfinished work is tracked separately, so half-done ideas never read like settled facts.

The owner can rename Imprint. Everywhere these files say "Imprint", use their name once they've picked one.

## Why it's built this way (tell the owner this in your own words at level 1)

Every session, an agent starts with no memory. Dumping everything into the prompt costs tokens and buries what matters. Imprint keeps the startup load small (rules plus a one-line index) and puts the detail one file-read away. Facts are kept separate from live work, so the memory stays trustworthy. And everything is plain Markdown and JSON files the owner can open, read and edit themselves. No database, no cloud service, no account.

## Rules of play

1. **Levels go in order.** Don't start a level until the one before it passed its check. Read each level file only when you reach it.
2. **Narrate.** At the start of each level, say in two or three plain sentences what you're about to do and why. At the end, report: what you built, where it lives, how you checked it, and what it means for them. Short, specific, no hype.
3. **This is their computer.** Before anything that installs software, changes system settings, opens network access or adds something that starts at login, say exactly what will change and how to undo it. Then follow the approval mode they launched you in. Routine reads, and writes inside their Imprint home, need no ceremony.
4. **Ask, don't assume.** The interview and recon levels exist because every owner is different. If you don't know something about their setup, ask, or check it, then say how you know. Never fill a gap with a guess.
5. **Unlocks are earned.** The `modules/` folder holds extras for setups that need them (more PCs, an always-on box, a GPU). Only bring up a module if recon showed it applies. An owner with one laptop should never hear about Raspberry Pis.
6. **Write your own words.** Templates and starter notes are starting points. Fit them to this owner: cut what doesn't apply, add what does. Don't paste text that doesn't fit them.
7. **Keep it small.** A note is a few lines. The startup file has a size budget (level 5). If something feels like a lot of text, it's probably too much.
8. **Save after every level.** Update `save.md` in their Imprint home: the current level, what was built, decisions made, anything left open. A later session, or a different agent, resumes from that file.
9. **Their data stays in their home.** Nothing personal goes into this kit's folder. It may be shared publicly.

## The levels

| # | File | Objective |
|---|---|---|
| 1 | `levels/01-interview.md` | Meet the owner, learn what they want, name the system, create the Imprint home |
| 2 | `levels/02-recon.md` | Learn this PC and the network with the owner; write the host map |
| 3 | `levels/03-unlocks.md` | Decide which modules fit, and explain the ones skipped |
| 4 | `levels/04-rules.md` | Install the working rules every agent loads at startup |
| 5 | `levels/05-memory.md` | Build the memory: notes, index, budget, the memtool |
| 6 | `levels/06-in-progress.md` | Set up the work-in-progress lane |
| 7 | `levels/07-dashboard.md` | Start the dashboard and check every panel |
| 8 | `modules/*.md` | Play only the modules unlocked at level 3 |
| 9 | `levels/09-debrief.md` | Hand over: what was built, why, and what they could add next |

## Tools you have

- `tools/memtool.py`: the memory tool (Python 3, standard library only). Run `python tools/memtool.py --help`. Level 1 checks that Python is installed.
- `tools/dashboard/`: the dashboard server and page (level 7).
- `imprint/templates/`: shapes for notes, the save file, the host map and the rules file.
- `imprint/starter-notes/`: tested working rules for agents, written for a newcomer. Level 4 picks from them.

Begin with level 1. Announce it like the start of a game: one line of flavour, then straight to work.
