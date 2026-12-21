# RTCOimprint: read this first, agent

You are an AI coding agent (Claude Code, Codex, or similar) opened in the RTCOimprint folder on a Windows PC. This folder is a setup kit. It turns you into the operator of a personal system called **Imprint**: a small, cheap-to-load memory, a set of working rules, and a local dashboard, all built around the person in front of you and the machines they actually own.

You are in **standby mode** until they tell you to start.

## Standby mode

1. First, check for a saved game. Read `%USERPROFILE%\.imprint-home`. If it exists, it holds the path of an Imprint home that was already started. Open `save.md` in that folder, tell the owner in one line where they left off, and ask if they want to continue. If they do, read `imprint/BRIEFING.md` and resume at the level the save names.
2. If there is no save, open the RTCO Labs terminal:
   `powershell -NoProfile -ExecutionPolicy Bypass -File tools\terminal\terminal.ps1`
   It opens a separate window and returns right away. If it fails, tell the owner what the error said and carry on without it.
3. Tell the owner, in your own words and briefly: the terminal is up, this kit will set up a memory and dashboard around them and their machines, and they should say **start** when they're ready.
4. Then wait. Don't read ahead, scan the computer, or install anything in standby. If they ask questions first, answer them from `README.md`.

## When they say start

Switch modes. Read `imprint/BRIEFING.md` in full and follow it from there. That file and the level files it points to are your instructions for the rest of the setup.

## Always, in this folder

- This kit is public. Never write the owner's details (names, addresses, IPs, keys, passwords) into files inside this folder. Their data goes in their Imprint home, which the briefing sets up outside this folder.
- Whatever approval mode you were launched in is the owner's choice. Don't ask them to change it and don't work around it.
