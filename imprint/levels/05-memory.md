# Level 5: Memory

**Objective:** make the memory something agents (and the owner) can keep using: the note format, the index, the size budget, and the everyday habits.
**Why it matters:** memory either stays small and true, or it rots. It rots when it fills with stale status, duplicates and guesses, and then agents trust it less than their own guesses. A few habits keep it useful for years.

```
memtool.py say --kind level --hold 0 "LEVEL 5 // MEMORY: teaching it to remember well"
```

## How the memory works (explain this to the owner in plain words)

- **One fact per note**, a few lines each, in `<home>\notes\`. Four types: `owner` (who they are, what they want), `rule` (how to work), `fact` (machines, accounts, where things live, decisions made), `pointer` (where to find something bigger: a folder, a document, a dashboard).
- **The description is the index line.** It's what every session sees, so it has to say enough to decide whether the note is worth opening. Keep it under 160 characters.
- **STARTUP.md is generated.** It holds the pinned rules in full, one line for every other note, and the open work in progress. Nobody edits it; `memtool.py build` regenerates it.
- **Links:** `[[note-name]]` inside a note points to another note. `check` flags links that go nowhere.
- **Durable only.** A note holds what will still be true next week. A problem being worked on, or something not verified yet, goes in work in progress (level 6). When a fact changes, update the note to the new fact. Don't stack up a history of fixes.
- **Say how you know** when it matters: seen directly, reported by someone, or inferred.

## The layers: small at the top, denser the further down

This is the core idea of the whole system, and how you'll find things from now on. Explain it to the owner using their own notes as the example. (The full philosophy behind it comes at the handover, once you've built every piece.)

| Layer | What | Read | Size |
|---|---|---|---|
| 0 | The marked block in the agent's own rules file | every session, automatically | a few lines: "load STARTUP.md" |
| 1 | `STARTUP.md`: pinned rules, one line per note, open work, open incidents | every session | budgeted, about 3,000 tokens |
| 2 | Notes: one fact each, with why and how to apply | when the index line matters | a few lines each |
| 3 | What notes point to: READMEs beside tools, hosts.json, project docs | when working in that area | as long as it needs |
| 4 | The raw source: the systems themselves, logs, past sessions | only to answer a specific question | unbounded |

Each layer down is read less often and holds more detail. Two rules keep it working:
- **Never pull a lower layer up.** If something is needed every session, promote a one-line hook, not the content.
- **Every layer points down.** An index line names its note, a note names its file, a file names its source. You should always be one step from more detail, and never have to scan.

## 1. Save what you've learned

Go back over the interview and recon. Anything durable that isn't a note yet (a preference, a decision, where something lives) becomes one now. Use `memtool.py new NAME --type TYPE --desc "..."` or write the file from `imprint/templates/note.md`.

## 2. The budget

`memtool.py build` prints the startup size against the budget (12 KB by default, about 3,000 tokens). If they're close:
1. Shorten long descriptions.
2. Unpin rules that don't need to load every time.
3. Merge notes that say nearly the same thing.
4. Only as a last resort, raise `budget_bytes` in `imprint.json`, and tell the owner what that costs: every session pays for it.

## 3. Teach the owner the three phrases

- **"Remember that..."**: the agent saves a durable fact as a note (or work in progress if it's still moving), then rebuilds.
- **"Forget..."** or **"that's wrong"**: the agent fixes or removes the note right away (`memtool.py rm NAME` moves it to `notes\.trash`).
- **"What do you know about...?"**: the agent searches the notes (`memtool.py find TEXT`). For *why* something was decided, it also searches past sessions (`memtool.py recall WORDS`, level 7).

Record these phrases in a pinned `rule` note named `memory-habits`, in your own words, so every future session knows them.

## New rules at this level

This one is about the memory you just learned, so it lands here. It's pinned: it should be in front of you every time you're about to write a note. Read each one, adjust the wording to fit this owner, mention it to them in a line, then add it:

```
memtool.py add imprint\starter-notes\memory-is-durable-only.md
```

## From the field

Read the "About memory" section of `imprint/FIELD-NOTES.md`.

## Check

- `memtool.py check` is all clear and the startup size is under budget.
- `memtool.py find` turns up something the owner told you in level 1.

## Report

Teach, don't just report (briefing rule 2): what you built, where it lives, why it's there and what it does for them, at the depth they chose. Give the note count by type and the startup size, plus the three phrases. Then:

```
memtool.py say --kind done "LEVEL 5 CLEAR // N notes, startup X KB of Y KB"
```
