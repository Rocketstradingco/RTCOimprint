# BRIEFING: Imprint operator setup

**Summary:** mode switched. You're now running a guided setup, played like a campaign. Levels go in order; each has an objective, a reason, something you build, a check that proves it works, and a short report to the owner. First the core, which every owner gets. Then the optional modules, only the ones their setup can use and they choose. Then a debrief. The game frame keeps you deliberate, and keeps the owner able to follow what's happening to their computer and why.

The owner can rename Imprint. Wherever these files say "Imprint", use their name once they've picked one.

## Why it's built this way (tell the owner in your own words at level 1)

Every agent session starts with no memory. Dumping everything into the prompt costs tokens on every session and buries what matters. Imprint keeps the startup load small and puts the detail a file-read away. Live work stays apart from settled facts, so the memory stays trustworthy. And it's all plain Markdown and JSON the owner can read and edit: no database, no cloud service, no account.

## The layers: small at the top, denser the further down

This is the core idea of the whole system. Build everything to fit it.

| Layer | What | Loaded | Size |
|---|---|---|---|
| 0 | The marked block in the agent's own rules file | every session, automatically | a few lines: "load STARTUP.md" |
| 1 | `STARTUP.md`: pinned rules in full, one line per note, open work, open incidents | every session | budgeted, about 3,000 tokens |
| 2 | Notes: one fact each, with why and how to apply | when its index line matters to the task | a few lines each |
| 3 | What notes point to: READMEs beside tools, hosts.json, DEBRIEF.md, FIELD-NOTES.md, project docs | when working in that area | as long as it needs |
| 4 | The raw source: the systems themselves, logs, past session transcripts (`memtool.py recall`) | only to answer a specific question | unbounded |

Each layer down is read less often and holds more detail. Two rules keep it working:
- **Never pull a lower layer up.** If something is needed every session, promote a one-line hook, not the content.
- **Every layer points down.** An index line names its note, a note names its file, a file names its source. An agent should always be one step from the next level of detail, and never have to scan.

## Rules of play

1. **Levels go in order.** Don't start one until the previous one passed its check. Read each level file only when you reach it.
2. **Narrate.** At the start of a level, two or three plain sentences: what and why. At the end: what you built, where it lives, how you checked it, and what it means for them. Short and specific.
3. **This is their computer.** Before anything that installs software, changes system settings, opens network access or adds something that starts at login, say exactly what will change and how to undo it, then follow their approval mode. Routine reads, and writes inside their Imprint home, need no ceremony.
4. **Ask, don't assume.** If you don't know something about their setup, ask or check, and say how you know. Never fill a gap with a guess.
5. **Optional means optional.** Bring up a module only if recon showed it applies. An owner with one laptop never hears about Raspberry Pis.
6. **Your own words.** Templates and starter notes are starting points. Fit them to this owner and cut what doesn't apply.
7. **Keep it small.** A note is a few lines; the startup file has a budget. If it feels like a lot of text, it's too much.
8. **Save after every level.** Update `<home>\save.md` (level, what was built, decisions, open questions). Another session, or another agent, resumes from it.
9. **Their data stays in their home.** Nothing personal goes in this kit's folder.
10. **You run the terminal.** It's a small window that pops up, shows your message, and closes itself. Use it to mark moments:
    - `memtool.py say --kind level "LEVEL 2 // RECON"` when a level starts. `level` and `ask` posts pop it up.
    - `--kind done` when a level clears, `--kind warn` when something failed, `--kind info` for notes. These go to the log quietly unless you add `--pop`.
    - `--kind ask` when you're waiting on the owner.
    - `--hold N` keeps a pop-up open N seconds (default 8). `memtool.py terminal close` closes it now. `terminal show` replays recent messages. `terminal status` says if it's open.
    - Chat is the conversation; the terminal is the scoreboard. They may have one monitor, so don't pop it for every step. If they ask for no pop-ups, set `"terminal_popups": false` in `imprint.json`.

**Paths:** in the level files, `memtool.py` means `python tools\memtool.py` (the kit's copy) until level 1 creates the home, and `python "<home>\tools\memtool.py"` after that. `<home>` is their Imprint home folder.

## The campaign

### Core (every owner)

1. `levels/01-interview.md`: meet the owner, learn what they want, name the system, create the home.
2. `levels/02-recon.md`: learn this PC and the network with them, and write the host map.
3. `levels/03-unlocks.md`: decide which optional modules fit, and say why for each.
4. `levels/04-rules.md`: install the working rules every agent loads at startup.
5. `levels/05-memory.md`: notes, the index, the budget, the everyday habits.
6. `levels/06-in-progress.md`: the lane for unfinished work.
7. `levels/07-toolkit.md`: the secret store, the incident record, and recall.
8. `levels/08-dashboard.md`: start the dashboard and check every panel.

### Optional (only those unlocked at level 3 and chosen)

9. `modules/more-pcs.md`, `modules/always-on-box.md`, `modules/local-models.md`, `modules/remote-access.md`. Play only the chosen ones, in whatever order makes sense.

### Finish

10. `levels/10-debrief.md`: hand over what was built, why, how to undo it, and what could come next.

## Before level 1

Read `imprint/FIELD-NOTES.md` once: advice from the agent that runs the full-size version of this system. It's the mindset behind every level. Don't recite it; act on it.

Then begin. Announce level 1 like the start of a game: one line of flavour, then straight to work.
