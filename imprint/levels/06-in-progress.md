# Level 6: Work in progress

**Objective:** set up the separate lane for unfinished work, and put one real project in it.
**Why it matters:** without it, half-finished work gets written into notes and reads like settled fact ("the backup works", when it only worked once). With it, every session sees what's open, what's next, and what not to touch, and the notes stay trustworthy.

```
memtool.py say --kind level --hold 0 "LEVEL 6 // IN PROGRESS: tracking unfinished work"
```

## The rule of thumb (tell the owner)

If it will change again within a week, or it isn't verified yet, it's work in progress. When it settles, the facts move into notes and the item closes.

## Commands

```
memtool.py wip start SLUG --title "What it is" --next "the next concrete step"
memtool.py wip note SLUG "what happened"            # a dated log line
memtool.py wip set SLUG --status paused --next "..." # active, paused or blocked
memtool.py wip show SLUG
memtool.py wip done SLUG --why "what settled it"    # then move the durable facts into notes
memtool.py wip list
```

Open items appear in STARTUP.md, so the next session sees them. A paused item isn't stale: carrying work across sessions is the whole point. `check` only flags active or blocked items untouched for two weeks.

## Steps

1. Ask the owner for one real thing they're working on, or want agents to help with next. Start an item for it, with a concrete next step.
2. Show them it appears in STARTUP.md (`memtool.py build`, then point to the "In progress" section).
3. Ending a session doesn't close an item. Unfinished work stays open, with a useful next step.

## New rules at this level

Work in progress exists because "done", "tested" and "seen working" are different claims. This rule is the habit behind that. Read each one, adjust the wording to fit this owner, mention it to them in a line, then add it:

```
memtool.py add imprint\starter-notes\say-how-you-know.md
```

## Check

`memtool.py wip list` shows their item, and STARTUP.md lists it.

## Report

Teach, don't just report (briefing rule 2): what you built, where it lives, why it's there and what it does for them, at the depth they chose. Then:

```
memtool.py say --kind done "LEVEL 6 CLEAR // tracking: <title>"
```
