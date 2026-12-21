# Level 8: Dashboard

**Objective:** start the dashboard, check every panel shows real data, and decide with the owner whether it starts at login.
**Why it matters:** the owner sees at a glance how much AI usage is left, whether their machines are up, and the state of the memory, without asking an agent and spending tokens on it.

```
memtool.py say --kind level --hold 0 "LEVEL 8 // DASHBOARD: bringing the screens online"
```

## What it is

`<home>\tools\dashboard\server.py`: one small Python program (standard library only) that serves a single page at `http://localhost:8420`. It listens only on this PC (127.0.0.1), so nothing else on the network can see it. Panels:

- **AI usage**: Claude and Codex limit windows and when they reset. It reads the sign-in files those tools already keep on this PC, and asks each vendor's own usage endpoint. Those endpoints are undocumented and may change; if one breaks, the panel shows the error and everything else keeps working.
- **This PC**: CPU (live graph), memory, every fixed disk, uptime.
- **Network**: every host in hosts.json, up or down, with a short history strip. A machine marked `always_on: false` shows as "off is normal", not as an outage.
- **Services**: the web pages listed in hosts.json.
- **Memory**: note count, startup size against the budget, which agents are wired, open work in progress, anything `check` flags.
- **Comms**: the same messages you post to the terminal.

## Steps

1. Check it runs: `python "<home>\tools\dashboard\server.py" --once` prints one snapshot. Read it. Every panel should have data, or a clear reason it doesn't (for example, Codex isn't installed).
2. Start it in the background, with no window:
   ```powershell
   Start-Process pythonw -ArgumentList '"<home>\tools\dashboard\server.py"' -WindowStyle Hidden
   ```
   (Put their real home path in place of `<home>`, and don't use `$home`: in PowerShell that's the user profile folder. `pythonw` is Python without a console window.)
3. Confirm it answers: `Invoke-RestMethod http://localhost:8420/api/state`. Then ask if they'd like it opened in their browser.
4. **Start at login?** Ask. If yes, put a shortcut in their Startup folder (no admin rights needed; to undo, delete the shortcut):
   ```powershell
   $s = (New-Object -ComObject WScript.Shell).CreateShortcut("$env:APPDATA\Microsoft\Windows\Start Menu\Programs\Startup\<Name> dashboard.lnk")
   $s.TargetPath = (Get-Command pythonw).Source; $s.Arguments = '"<home>\tools\dashboard\server.py"'; $s.Save()
   ```
5. Offer a desktop shortcut that opens the page: a `.url` file holding `[InternetShortcut]` and `URL=http://localhost:8420`.
6. Write a `pointer` note `dashboard`: where it lives, the address, how it starts, how to stop it (end `pythonw.exe` running server.py, in Task Manager).

To use another port, change `dashboard_port` in `imprint.json` and restart it.

## New rules at this level

You just started something that runs on its own, and wrote a note pointing to it. These two rules are the habits behind that: it isn't done until it's seen working, and it isn't finished until it's documented. Read each one, adjust the wording to fit this owner, mention it to them in a line, then add it:

```
memtool.py add imprint\starter-notes\done-means-seen-working.md imprint\starter-notes\document-what-you-build.md
```

## From the field

Read the "About building" section of `imprint/FIELD-NOTES.md`.

## Check

- `/api/state` answers, and the snapshot has data in every panel that applies.
- If they chose start-at-login, the shortcut exists. (The true test is their next sign-in; mention it in the debrief.)

## Report

Teach, don't just report (briefing rule 2): what you built, where it lives, why it's there and what it does for them, at the depth they chose. Then:

```
memtool.py say --kind done "LEVEL 8 CLEAR // dashboard live on http://localhost:8420"
```

Then go to the modules unlocked at level 3, one at a time, in the order they make sense. If none unlocked, go straight to level 10.
