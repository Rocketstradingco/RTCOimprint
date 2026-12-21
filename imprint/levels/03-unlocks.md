# Level 3: Unlocks

**Objective:** decide which extra modules fit this owner, using what recon found, and say why for each.
**Why it matters:** a kit that teaches everything teaches nothing. A one-laptop owner needs a clean, small setup. An owner with a rack of Pis needs the extras. The point is the right setup for them, not the biggest one.

```
memtool.py say --kind level --hold 0 "LEVEL 3 // UNLOCKS: choosing your modules"
```

## The modules

| Module | Unlocks when recon found... | What it adds |
|---|---|---|
| `modules/more-pcs.md` | other PCs or Linux machines the owner wants agents to work on | SSH between machines, one shared memory, the "which machine am I on" rule |
| `modules/always-on-box.md` | a Pi, NAS, home server or mini PC that stays on | a home for scheduled jobs and anything that must keep running while the PC sleeps |
| `modules/local-models.md` | a GPU with 6 GB+ of video memory, and an owner curious about running AI locally | a local model server, picking a model size that fits, and when local beats cloud |
| `modules/remote-access.md` | the owner wants the dashboard or their machines from their phone or away from home | a private network overlay, instead of opening ports on the router |

## Steps

1. Read the unlock signals in `save.md`.
2. Tell the owner which modules unlocked and which didn't, one line each, with the reason. For example: "Local models: skipped. Your laptop has integrated graphics, so a local model would be slow enough to frustrate you."
3. The owner decides. They can turn down an unlocked module, or ask for a locked one anyway (then say what it needs that they don't have yet). Modules are played after the dashboard (level 9), so the core setup comes first.
4. Write the decision in `save.md`: unlocked, declined, and locked with the reason.

Don't open the module files yet. They're read when they're played.

## Check

`save.md` has a modules section the owner agreed to.

## Report

Teach, don't just report (briefing rule 2): what you built, where it lives, why it's there and what it does for them, at the depth they chose. Then:

```
memtool.py say --kind done "LEVEL 3 CLEAR // modules: <list or none>"
```
