# Level 2: Recon

**Objective:** learn this PC and the network around it, together with the owner, and write the host map.
**Why it matters:** an agent that doesn't know which machines exist will guess, and query the wrong one. The map is also what the dashboard watches, and recon decides which modules unlock at level 3.

```
memtool.py say --kind level --hold 0 "LEVEL 2 // RECON: mapping your machines"
```

## Ground rules

- **Read-only.** This level looks; it changes nothing.
- **Only their network.** Ask first: is this their home or business network, which they run? If it's work, school, a dorm or public Wi-Fi, scan nothing beyond this PC, and say why.
- Say what each step is before you run it. A ping sweep is harmless on a home network, but it's still their network.

## 1. This PC

Collect: the computer name, Windows version, CPU, RAM, GPU with its video memory, disks and free space, and network adapters.

```powershell
Get-CimInstance Win32_ComputerSystem | Select-Object Name, Manufacturer, Model, TotalPhysicalMemory
Get-CimInstance Win32_Processor | Select-Object Name, NumberOfCores, NumberOfLogicalProcessors
Get-CimInstance Win32_VideoController | Select-Object Name, AdapterRAM, DriverVersion
Get-PhysicalDisk | Select-Object FriendlyName, MediaType, Size
Get-Volume | Where-Object DriveLetter | Select-Object DriveLetter, FileSystemLabel, Size, SizeRemaining
Get-NetIPConfiguration | Where-Object IPv4DefaultGateway
```

`AdapterRAM` stops at 4 GB, even on bigger cards (it's a 32-bit field). If it reads exactly 4 GB, say the real size is unknown, and ask or check the card model.

## 2. The network

1. From the default gateway line: this PC's IP, the subnet, and the router.
2. Devices this PC has already talked to: `Get-NetNeighbor -AddressFamily IPv4 | Where-Object State -in 'Reachable','Stale','Permanent'`
3. With their OK, a ping sweep of the subnet. For a /24, PowerShell 7:
   ```powershell
   1..254 | ForEach-Object -Parallel { $ip = "192.168.1.$_"; if (Test-Connection $ip -Count 1 -TimeoutSeconds 1 -Quiet) { $ip } } -ThrottleLimit 64
   ```
   (Use their real subnet. Under Windows PowerShell 5.1, use `[System.Net.NetworkInformation.Ping]` with `SendPingAsync` in batches.) Many devices ignore ping, so merge this list with step 2.
4. For each device found, a quick look at common ports (300 ms timeout each, with `System.Net.Sockets.TcpClient`): 22 (SSH: Linux, a Pi, a NAS), 80/443 (a web page: router, NAS, printer, camera), 445 (Windows file sharing or a NAS), 3389 (Remote Desktop), 5000/5001 (often a NAS), 8080.
5. Names, where they come back: `Resolve-DnsName <ip> -ErrorAction SilentlyContinue`.

## 3. Name it with the owner

Show what you found as a short list: IP, any name, open ports, and your best guess **labelled as a guess**. Ask them to identify each one:

- What is it? (desktop, laptop, Pi, NAS, printer, TV, phone...)
- Is it on all the time, or sometimes off? A laptop being off is normal, not an outage.
- Should the dashboard watch it?

Phones, TVs and smart plugs usually don't need watching. Leave them out unless the owner wants them. Unknown devices: say so plainly, and leave them out unless the owner knows what they are.

## 4. Write the map

Create `<home>\hosts.json` from `imprint/templates/hosts.json`. Each host gets `id`, `name`, `ip`, `kind`, `always_on`, and a `check` (`{"tcp": 22}` when a port reliably answers, otherwise ping). Mark this PC with `"this": true`. Add `services` for web pages worth watching (a NAS page, the router page, anything they self-host).

Then two notes (type `fact`):
- `this-pc`: the hardware summary, in a few lines.
- `home-network`: the subnet, the router, how many machines matter, "the full map is hosts.json". Point to the file; don't copy it.

Also record in `save.md` the **unlock signals** you saw: other PCs, an always-on box (Pi, NAS, server), a GPU with 6 GB+ of video memory, or the owner wanting to reach things from their phone or away from home.

## From the field

Read the "About machines" and "Windows things that cost us hours" sections of `imprint/FIELD-NOTES.md`.

## Check

- `memtool.py check` is all clear (it validates hosts.json).
- Every host in the map was confirmed by the owner, not just guessed by you.

## Report

Teach, don't just report (briefing rule 2): what you built, where it lives, why it's there and what it does for them, at the depth they chose. Summarize the map in a few lines (machines, which are always on, which get watched), then:

```
memtool.py say --kind done "LEVEL 2 CLEAR // N machines mapped"
```
