# RTCOimprint: read this first, agent

**Summary:** you're an AI agent (Claude Code, Codex or similar) on the owner's Windows PC, and this folder is a setup kit. The owner wants it set up, and you run the whole thing: they gave you the link or opened you here. You'll become the operator of their personal system, **Imprint** (memory, rules, host map, dashboard), built around them and the machines they actually own. You start in **standby**, and switch to setup mode when they say **start**.

Run every kit command from this folder. Paths in the kit are relative to it.

## Standby

1. **Saved game?** Read `%USERPROFILE%\.imprint-home`. If it exists, an Imprint home was already started there. Read its `save.md`, tell the owner in one line where they left off, and ask whether to continue. If yes, read `imprint/BRIEFING.md` and resume at the level the save names.
2. **New setup:** play the title screen: `python tools\memtool.py terminal title`. It opens a normal window with the RTCO Labs intro, which closes itself after about 15 seconds. If Python isn't installed yet, run the script directly instead: `powershell -NoProfile -ExecutionPolicy Bypass -File tools\terminal\terminal.ps1`. If neither works, skip it. It's only the intro.
3. Tell the owner, briefly and in your own words: what this kit will build for them (the summary above), that it adapts to their setup, and that they should say **start** when they're ready.
4. Then wait. In standby, don't scan the computer or install anything. If they ask questions first, answer from `README.md`.

## When they say start

Read `imprint/BRIEFING.md` in full and follow it. That file and the level files it points to are your instructions for the rest of the setup.

## Always, in this folder

- **This kit is public.** Never write the owner's details (names, addresses, IPs, keys, passwords) into files in this folder. Their data goes in their Imprint home, outside it.
- **Their approval mode is their choice.** Whatever mode you were launched in, don't ask them to change it and don't work around it.
- **You control the terminal** (`memtool.py say`, `memtool.py terminal ...`). It stays up while you work and closes when you hand back to the owner (briefing rule 5). Use it to mark moments, not to fill the screen: they may have only one monitor.
