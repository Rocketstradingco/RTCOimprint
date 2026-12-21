# Level 10: Debrief

**Objective:** hand the system over: what was built, why, how to use it, how to undo it, and what could come next.
**Why it matters:** the owner should be able to run, change or remove every piece of this without you. Anything they can't explain to themselves isn't really theirs yet.

```
memtool.py say --kind level "LEVEL 10 // DEBRIEF: handing over the keys"
```

## 1. Write `<home>\DEBRIEF.md`

In your own words, for this owner, one page:

- **What you have:** each piece, where it lives, and what it's for (memory, rules, host map, dashboard, modules played).
- **How to use it day to day:** the three memory phrases, how work in progress works, the secret store, the incident record and recall, the dashboard address, and that the terminal pops up briefly when an agent starts something or needs them.
- **Why it's built this way:** small startup load, plain files they can read, facts kept apart from live work.
- **How to undo everything:** `memtool.py wire --off`; delete the Startup and desktop shortcuts if made; stop the dashboard; delete the home folder and `%USERPROFILE%\.imprint-home`; delete `%LOCALAPPDATA%\imprint`. Plus each module's own undo steps.
- **Modules not played**, and what would unlock them.
- **Ideas for later**, two or three, fitted to their goals from level 1. Not a sales pitch.

## 2. Close out

- Add a `pointer` note `field-notes`: "`<home>\FIELD-NOTES.md` holds advice for growing this system; read it before adding machines, tools or agents."
- Run `memtool.py check` and `memtool.py build` one last time.
- Mark `save.md` complete.
- Suggest they open a **fresh** agent session and ask it something like "what do you know about me and my machines?" That's the real proof the memory loads.

## Report

A short summary in chat, then:

```
memtool.py say --kind done "SETUP COMPLETE // <Name> is online. Welcome, operator."
```

Standby mode is over. From here on you're a normal agent working with their memory and rules. The kit folder isn't needed any more; they can keep it or delete it.
