# Level 4: Rules

**Objective:** give every agent on this PC the same working rules, loaded automatically at the start of every session.
**Why it matters:** most frustration with agents comes from the same handful of habits: guessing, charging ahead, repeating warnings, not checking their own work. Written rules fix that once, not every session. Every rule costs tokens on every session, though, so the set stays short.

```
memtool.py say --kind level "LEVEL 4 // RULES: setting how agents work for you"
```

## 1. The first rules

Rules arrive in stages. Here you add only the first five: the ones about how you deal with the owner, which matter from the first minute. The rest come at the levels where they're first needed, so each gets practised before the next one lands. Rules loaded all at once read as a wall; picked up one at a time, they become habits.

- `answer-the-owner-first` (pinned)
- `never-guess` (pinned)
- `confirm-hard-to-undo` (pinned)
- `state-a-risk-once`
- `owner-facts-beat-tool-output`

**Pinned** rules load in full every session. Unpinned ones load as one index line, and the agent opens them when they're relevant. Keep the pinned set small: five or six by the end is plenty.

Read each one, adjust the wording to this owner, tell them about it in a line, then add them:

```
memtool.py add imprint\starter-notes\answer-the-owner-first.md imprint\starter-notes\never-guess.md imprint\starter-notes\confirm-hard-to-undo.md imprint\starter-notes\state-a-risk-once.md imprint\starter-notes\owner-facts-beat-tool-output.md
```

Edit the copies in `<home>\notes\` if the wording should fit them better.

## 2. Add the owner's own rules

Take the "AI annoyed me" answers from level 1. Each becomes a `rule` note: the rule in one sentence, then **Why:** (what happened, in their words) and **How to apply:** (what to do instead). Ask if anything else bugs them. Their rules beat the starter rules wherever the two disagree.

## 3. Wire it in

```
memtool.py wire --claude          # if Claude Code is installed
memtool.py wire --codex           # if Codex is installed
```

What that does, and you explain it before running:
- Claude Code reads `%USERPROFILE%\.claude\CLAUDE.md` at the start of every session. `wire` adds a small marked block there that imports `<home>\STARTUP.md`.
- Codex reads `%USERPROFILE%\.codex\AGENTS.md`. Codex can't import files, so `wire` copies the startup memory into a marked block there, and refreshes it on every `build`.
- Anything already in those files stays as it is. Only the marked block belongs to Imprint, and `memtool.py wire --off` removes it.

If either file already exists, show the owner what's in it first. Their existing instructions matter: anything that conflicts with the new rules should be settled now.

## Check

- `memtool.py check` is all clear.
- The wired file(s) contain the `imprint:begin` block, and `STARTUP.md` lists the rules.
- The real test comes after setup: a fresh session should follow the rules without being told. Mention it in the debrief.

## Report

Name the rules now loaded, one line each, including their own. Say more arrive as the setup goes. Then:

```
memtool.py say --kind done "LEVEL 4 CLEAR // N rules loaded into <agents>"
```
