# Module: Remote access

**Unlocked because** the owner wants to see the dashboard or reach their machines from their phone, or from away from home.
**Objective:** private access from anywhere, without opening anything on the router.
**Why it matters:** forwarding ports on the router puts their machines on the open internet. A private overlay network gives the same reach to their own devices only.

```
memtool.py say --kind level --hold 0 "MODULE // REMOTE ACCESS: reaching home from anywhere"
```

## Steps

1. **Pick an overlay.** Tailscale is the simplest: a free personal plan, an app for Windows, Linux, Android and iOS, and devices find each other by name. ZeroTier and plain WireGuard work too, but take more setup. The owner signs in with their own account. You never handle their password.
2. **Install it** on this PC and the phone (and on other machines if More PCs was played). Follow their approval mode for the install.
3. **The dashboard.** It listens only on 127.0.0.1, so it's invisible even on the overlay. To reach it from the phone, the owner chooses one of:
   - `tailscale serve` (or the equivalent): publishes the local page to their own overlay only. Nothing changes in the dashboard.
   - Bind the dashboard to the overlay address: add `"bind": "<overlay IP>"` to `imprint.json` and restart the dashboard. It then answers only on that address (so `localhost` stops working; use the overlay IP on the PC too). Never use `0.0.0.0` on a laptop that joins public Wi-Fi.
4. **Never** set up router port forwarding for any of this, and never use a "funnel" or public-sharing feature unless the owner explicitly wants something public. In that case, explain once that the dashboard has no login.
5. **A `fact` note**: which overlay, which devices are on it, the address that opens the dashboard from the phone, and how to remove a device.

## Undo

Remove the device in the overlay's admin page, and uninstall the app.

## Check and report

Teach, don't just report (briefing rule 2): what this module added, why, and what it does for them, at the depth they chose.

The owner opens the dashboard on their phone, using mobile data rather than home Wi-Fi.

```
memtool.py say --kind done "MODULE CLEAR // dashboard reachable from your phone"
```
