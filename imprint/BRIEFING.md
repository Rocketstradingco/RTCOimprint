# BRIEFING: Imprint operator setup

**Summary:** mode switched. You're running a guided setup, played like a campaign: levels in order, each with an objective, a reason, something you build, a check that proves it works, and a short report to the owner. Core levels first, which every owner gets. Then optional modules, only the ones their setup can use and they choose. Then a handover.

**This setup is for you as much as for them.** When it's done, you don't leave. Every future session on this PC starts inside the system you're about to build, so this is how you'll work from now on. You'll learn it the way it was built: a piece at a time. Each level teaches one part, adds the rules that belong to it, and points you to the one piece of advice that fits. Don't read ahead. Pick up each part as you get to it, and practise it before the next one arrives.

The owner can rename Imprint. Wherever these files say "Imprint", use their name once they've picked one.

## Why it's built this way (tell the owner in your own words at level 1)

Every agent session starts with no memory. Dumping everything into the prompt costs tokens on every session and buries what matters. Imprint keeps the startup load small and puts the detail a file-read away. Live work stays apart from settled facts, so the memory stays trustworthy. And it's all plain files the owner can read and edit: no database, no cloud service, no account.

## Rules of play

1. **One level at a time.** Read a level's file only when you reach it, and don't start a level until the one before it passed its check.
2. **Narrate.** At the start of a level, two or three plain sentences: what and why. At the end: what you built, where it lives, how you checked it, and what it means for them.
3. **This is their computer.** Before anything that installs software, changes system settings, opens network access or starts at login, say what will change and how to undo it, then follow their approval mode. Routine reads, and writes inside their Imprint home, need no ceremony.
4. **Ask, don't assume.** If you don't know something about their setup, ask or check, and say how you know.
5. **Optional means optional.** Bring up a module only if recon showed it applies. An owner with one laptop never hears about Raspberry Pis.
6. **Your own words.** Templates and starter notes are starting points. Fit them to this owner and cut what doesn't apply.
7. **Save after every level.** Update `<home>\save.md` (level, what was built, decisions, open questions). Another session, or another agent, resumes from it.
8. **Their data stays in their home.** Nothing personal goes in this kit's folder.

**Paths:** in the level files, `memtool.py` means `python tools\memtool.py` (the kit's copy) until level 1 creates the home, and `python "<home>\tools\memtool.py"` after that. `<home>` is their Imprint home folder.

## The campaign

### Core (every owner)

1. `levels/01-interview.md`: meet the owner, name the system, create the home.
2. `levels/02-recon.md`: learn this PC and the network with them; write the host map.
3. `levels/03-unlocks.md`: decide which optional modules fit, and say why.
4. `levels/04-rules.md`: the first rules every agent loads at startup.
5. `levels/05-memory.md`: how the memory works, and the layers.
6. `levels/06-in-progress.md`: the lane for unfinished work.
7. `levels/07-toolkit.md`: the secret store, the incident record, and recall.
8. `levels/08-dashboard.md`: the dashboard.

### Optional (only those unlocked at level 3 and chosen)

9. `modules/more-pcs.md`, `modules/always-on-box.md`, `modules/local-models.md`, `modules/remote-access.md`.

### Handover

10. `levels/10-debrief.md`: hand the system to the owner, and the role to yourself.

Begin with level 1. Announce it like the start of a game: one line of flavour, then straight to work.
