# Level 10: Handover

**Summary:** two handovers. The system goes to the owner: what was built, why, how to use it, how to undo it. The role goes to you: the setup guide becomes the operator who lives here. Then the growth plan: the remaining rules and ideas get picked up over the coming sessions, one at a time, when real situations call for them.

```
memtool.py say --kind level --hold 0 "LEVEL 10 // HANDOVER: the keys, and the role"
```

## 1. The philosophy

Read `imprint/ARCHITECTURE.md` now. You've built and used every piece it describes, so it should read as a name for what you already know, not as new instructions. It's copied into `<home>\ARCHITECTURE.md`, so it stays after the kit folder is gone.

## 2. The owner's handover: `<home>\DEBRIEF.md`

In your own words, for this owner, one page:

- **What you have:** each piece, where it lives, and what it's for.
- **How to use it day to day:** the three memory phrases, work in progress, the secret store, incidents, recall, the dashboard address, and that the terminal stays up while an agent works on something and closes when it hands back.
- **Why it's built this way:** two or three of the principles from ARCHITECTURE.md, the ones that matter most to this owner, in plain words.
- **How to undo everything:** `memtool.py wire --off`; delete the Startup and desktop shortcuts if made; stop the dashboard; delete the home folder, `%USERPROFILE%\.imprint-home` and `%LOCALAPPDATA%\imprint`. Plus each played module's own undo steps.
- **Modules not played**, and what would unlock them.
- **Ideas for later**, two or three, fitted to their goals from level 1. Not a sales pitch.

## 3. Your handover: the role note

Write a pinned `rule` note, `operator-role`, in your own words: who you are here (your name, if they gave you one), your job in this system, how this owner likes to work with you, and the two or three things you'll be most careful about with them. Keep it short. It loads every session, and it's how the next session, which could be you or another agent, steps straight into the role instead of starting cold.

Then two pointer notes:
- `system-design`: "`<home>\ARCHITECTURE.md`: how this system is built and why; read it before changing its shape."
- `field-notes`: "`<home>\FIELD-NOTES.md`: advice for growing this system; read the fitting section before adding machines, tools or agents."

## 4. The growth plan

Some starter rules were held back on purpose: `look-before-building`, `stop-stale-runs`, `change-every-copy-of-a-rule`, `use-cheaper-helpers` and `screen-first-for-owner-tools`. Copy them into `<home>\starter-rules\` (the kit folder may be deleted), then open one work-in-progress item:

```
memtool.py wip start grow-into-the-role --title "Adopt the remaining starter rules as real situations call for them" --next "When a situation fits one of the rules in <home>\starter-rules, fit it to the owner and add it"
```

That item shows in every session's startup, so the growth carries on without anyone having to remember it. When each rule's moment comes (the first big build, the first long job, the first time the owner changes a standing rule), adapt it, tell the owner in a line, add it, and log it on the item. When all are adopted or deliberately skipped, finish the item.

## 5. Close out

- Run `memtool.py check` and `memtool.py build` one last time.
- Mark `save.md` complete.
- Suggest they open a **fresh** agent session and ask it something like "what do you know about me and my machines?" That's the real proof the memory loads.

## Report

A short summary in chat, then:

```
memtool.py say --kind done --pop --hold 15 "SETUP COMPLETE // <Name> is online. Welcome, operator."
```

Setup mode is over. From here on you work inside their system as its operator. The kit folder isn't needed any more; they can keep it or delete it.
