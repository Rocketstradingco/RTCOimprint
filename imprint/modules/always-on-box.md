# Module: Always-on box

**Unlocked because** recon found a machine that stays on all the time: a Raspberry Pi, a NAS, a home server or a mini PC.
**Objective:** give that machine a clear job as the place for things that must run while the PC is off or asleep.
**Why it matters:** a desktop gets shut down, sleeps, reboots for updates. Anything scheduled on it runs late or not at all. An always-on box makes "every night at 3 am" actually happen.

```
memtool.py say --kind level --hold 0 "MODULE // ALWAYS-ON BOX: giving it a job"
```

## Steps

1. **Confirm it's really always on.** Ask the owner. Then mark it `"always_on": true` in hosts.json. Mark their PC `"always_on": false` if it gets switched off, so the dashboard shows "off is normal", not an outage.
2. **Reach it.** If the More PCs module wasn't played, set up SSH to this box now (the same steps as `modules/more-pcs.md`, part 1, for just this machine).
3. **Agree its job.** Typical jobs: scheduled tasks (backups, nightly `memtool.py check`, downloads), small services the owner wants up all the time, and watching the other machines. Write down only what the owner actually wants, not a wish list.
4. **Schedule properly.** On Linux, a systemd timer (or cron) on the box itself, for jobs that touch its own files. Each job gets a one-line description and a log file. Services that the owner relies on should start at boot. Tools they use now and then should not.
5. **A `fact` note** for the box: what it is, its address, its job, where its logs are, and how to restart what runs there.

## Optional: run the dashboard there

The dashboard is written for Windows (CPU and disk readings use Windows calls). On a Linux box, leave it on the PC for now. A Linux edition of this kit is planned. Until then the box just shows up as a watched host.

## Undo

Disable the timers or services you added (`systemctl disable --now NAME`), and remove their files. Each should be listed in the box's note.

## Check and report

Teach, don't just report (briefing rule 2): what this module added, why, and what it does for them, at the depth they chose.

The box shows up in the dashboard; any scheduled job has run once by hand and written its log.

```
memtool.py say --kind done "MODULE CLEAR // always-on box: <job>"
```
