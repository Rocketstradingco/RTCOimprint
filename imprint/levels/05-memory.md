# Level 5: Memory

**Objective:** make the memory something agents (and the owner) can keep using: the note format, the index, the size budget, and the everyday habits.
**Why it matters:** memory either stays small and true, or it rots. It rots when it fills with stale status, duplicates and guesses, and then agents trust it less than their own guesses. A few habits keep it useful for years.

```
memtool.py say --kind level "LEVEL 5 // MEMORY: teaching it to remember well"
```

## How the memory works (explain this to the owner in plain words)

- **One fact per note**, a few lines each, in `<home>\notes\`. Four types: `owner` (who they are, what they want), `rule` (how to work), `fact` (machines, accounts, where things live, decisions made), `pointer` (where to find something bigger: a folder, a document, a dashboard).
- **The description is the index line.** It's what every session sees, so it has to say enough to decide whether the note is worth opening. Keep it under 160 characters.
- **STARTUP.md is generated.** It holds the pinned rules in full, one line for every other note, and the open work in progress. Nobody edits it; `memtool.py build` regenerates it.
- **Links:** `[[note-name]]` inside a note points to another note. `check` flags links that go nowhere.
- **Durable only.** A note holds what will still be true next week. A problem being worked on, or something not verified yet, goes in work in progress (level 6). When a fact changes, update the note to the new fact. Don't stack up a history of fixes.
- **Say how you know** when it matters: seen directly, reported by someone, or inferred.

## The layers (explain with the table in the briefing)

Small at the top, denser further down: the startup file every session reads, then notes read when relevant, then the files and sources notes point to. Show the owner where their own notes sit in it. The rule that keeps it cheap: if something is needed every session, promote a one-line hook, never the content.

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

## Check

- `memtool.py check` is all clear and the startup size is under budget.
- `memtool.py find` turns up something the owner told you in level 1.

## Report

Give the note count by type and the startup size, plus the three phrases. Then:

```
memtool.py say --kind done "LEVEL 5 CLEAR // N notes, startup X KB of Y KB"
```
