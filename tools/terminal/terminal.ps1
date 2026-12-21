<#
  RTCO Labs terminal for RTCOimprint. It opens, shows something, and closes itself.

  terminal.ps1            opens the title screen in its own window and returns at once
  terminal.ps1 -Popup     opens a short pop-up with the agent's new messages (memtool.py say does this)
  The agent controls it with memtool.py: say (--pop, --hold N, --quiet) and terminal title|show|close|status.

  Always a normal window, never full screen. It closes itself a few seconds after its last message,
  or as soon as any key is pressed. In work mode (hold 0, set with --hold 0) it stays up until the agent
  runs `memtool.py terminal close` at the end of its task, or a key is pressed. Messages live in %LOCALAPPDATA%\imprint\comms.log.
  Display only: it changes nothing else on the computer.
#>
param([switch]$Render, [switch]$Popup)

$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$self = Join-Path $here 'terminal.ps1'

if (-not $Render) {
    $shell = if (Get-Command pwsh -ErrorAction SilentlyContinue) { 'pwsh' } else { 'powershell' }
    $argList = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', "`"$self`"", '-Render')
    if ($Popup) { $argList += '-Popup' }
    if (Get-Command wt -ErrorAction SilentlyContinue) {
        Start-Process wt -ArgumentList (@('-w', 'new', '--title', '"RTCO LABS"', $shell) + $argList)
    } else {
        Start-Process $shell -ArgumentList $argList
    }
    return
}

# ---- shared ------------------------------------------------------------------
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
try { $Host.UI.RawUI.WindowTitle = 'RTCO LABS' } catch { }
try { [Console]::CursorVisible = $false } catch { }

$e      = [char]27
$red    = "$e[38;2;220;20;60m"
$dim    = "$e[38;2;110;20;35m"
$cyan   = "$e[38;2;0;200;220m"
$grey   = "$e[38;2;140;140;150m"
$white  = "$e[38;2;235;235;240m"
$bold   = "$e[1m"
$reset  = "$e[0m"

$state = Join-Path $env:LOCALAPPDATA 'imprint'
New-Item -ItemType Directory -Force $state | Out-Null
$log      = Join-Path $state 'comms.log'
$seenFile = Join-Path $state 'terminal.seen'
$pidFile  = Join-Path $state 'terminal.pid'
$closeFlag = Join-Path $state 'terminal.close'
$holdFile = Join-Path $state 'terminal.hold'
Remove-Item $closeFlag -ErrorAction SilentlyContinue
if (-not (Test-Path $log)) { New-Item -ItemType File $log | Out-Null }
Set-Content -Path $pidFile -Value $PID
Remove-Item (Join-Path $state 'terminal.launched') -ErrorAction SilentlyContinue   # up now: no longer starting

function Pad([string]$s) {
    $w = 80
    try { $w = $Host.UI.RawUI.WindowSize.Width } catch { }
    (' ' * [Math]::Max(0, [int](($w - $s.Length) / 2))) + $s
}
function Type-Line([string]$text, [string]$color, [int]$ms = 12) {
    foreach ($ch in $text.ToCharArray()) { Write-Host -NoNewline "$color$ch"; Start-Sleep -Milliseconds $ms }
    Write-Host $reset
}
function Key-Pressed {
    try { if ([Console]::KeyAvailable) { $null = [Console]::ReadKey($true); return $true } } catch { }
    return $false
}
function Read-Log { @(Get-Content -Encoding UTF8 $log) }
function Get-Seen { try { [int](Get-Content $seenFile -ErrorAction Stop) } catch { 0 } }
function Close-Out { Remove-Item $pidFile, $closeFlag, $holdFile -ErrorAction SilentlyContinue; exit 0 }   # exit 0 so the window closes
function Get-Hold([int]$default) { try { [int](Get-Content $holdFile -ErrorAction Stop) } catch { $default } }

# Countdown on one line; any key ends it early. Returns $true if new messages arrived meanwhile.
# $seconds 0 = work mode: no countdown, it waits for the agent's close (or a key).
function Wait-Close([int]$seconds, [switch]$WatchLog) {
    $start = (Read-Log).Count
    $work = $seconds -le 0
    if ($work) { Write-Host -NoNewline "`r   $dim(open while your agent works; any key closes now)  $reset" }
    for ($i = $seconds * 4; $work -or $i -gt 0; $i--) {
        if ($work -and (Get-Hold 0) -gt 0) { return $true }   # the hold changed (a question): go round and count down
        if (-not $work -and $i % 4 -eq 0) { Write-Host -NoNewline "`r   $dim(closes in $([int]($i / 4))s; any key closes now)  $reset" }
        if ((Key-Pressed) -or (Test-Path $closeFlag)) { return $false }
        if ($WatchLog -and (Read-Log).Count -gt $start) { Write-Host "`r$(' ' * 60)"; return $true }
        Start-Sleep -Milliseconds 250
    }
    return $false
}

$styles = @{
    level = @($red, '>>'); done = @($cyan, 'ok'); ask = @($white, '??')
    warn  = @($red, '!!'); info = @($grey, '--')
}
function Show-Message([string]$raw) {
    $parts = $raw -split "`t", 3            # 2026-01-01 12:00<TAB>kind<TAB>text
    if ($parts.Count -lt 3) { return }
    $style = $styles[$parts[1]]; if (-not $style) { $style = $styles['info'] }
    Write-Host -NoNewline "   $dim$(($parts[0] -split ' ')[-1])$reset $($style[0])$bold$($style[1])$reset "
    Type-Line $parts[2] $style[0] $(if ($parts[1] -eq 'level') { 14 } else { 5 })
}

# ---- pop-up: show what's new, linger while more arrives, then close ------------
if ($Popup) {
    $name = 'IMPRINT'
    try {
        $h = (Get-Content (Join-Path $HOME '.imprint-home') -Raw).Trim()
        $name = ((Get-Content (Join-Path $h 'imprint.json') -Raw | ConvertFrom-Json).name).ToUpper()
    } catch { }
    Clear-Host
    Write-Host ''
    Write-Host "   $red$bold+$reset  $white${bold}RTCO LABS$reset  $dim//$reset  $grey$name  //  INCOMING$reset"
    Write-Host "   $dim$('-' * 60)$reset"
    while ($true) {
        $all = Read-Log
        $seen = [Math]::Min((Get-Seen), $all.Count)
        if ($all.Count -gt $seen) {
            foreach ($m in $all[$seen..($all.Count - 1)]) { Show-Message $m }
            Set-Content $seenFile $all.Count
        }
        Write-Host ''
        if (-not (Wait-Close (Get-Hold 8) -WatchLog)) { Close-Out }
    }
}

# ---- title screen --------------------------------------------------------------
# Braille art needs a font that has it (Windows Terminal's Cascadia does); old consoles get blocks.
$logo = Get-Content -Encoding UTF8 (Join-Path $here $(if ($env:WT_SESSION) { 'logo-braille.txt' } else { 'logo-blocks.txt' }))

Clear-Host
Write-Host ''
$width = ($logo | Measure-Object -Property Length -Maximum).Maximum
foreach ($line in $logo) { Write-Host "$dim$(Pad ($line.PadRight($width)))$reset"; Start-Sleep -Milliseconds 25 }
$top = [Console]::CursorTop - $logo.Count     # second pass: light the mark top to bottom
for ($i = 0; $i -lt $logo.Count; $i++) {
    try { [Console]::SetCursorPosition(0, $top + $i) } catch { break }
    Write-Host "$red$bold$(Pad ($logo[$i].PadRight($width)))$reset"
    Start-Sleep -Milliseconds 30
}
Write-Host ''
Write-Host "$white$bold$(Pad 'R T C O   L A B S')$reset"
Write-Host "$grey$(Pad 'IMPRINT  //  OPERATOR SETUP KIT')$reset"
Write-Host ''

$os  = (Get-CimInstance Win32_OperatingSystem -ErrorAction SilentlyContinue).Caption
$cpu = (Get-CimInstance Win32_Processor -ErrorAction SilentlyContinue | Select-Object -First 1).Name
$ram = [Math]::Round(((Get-CimInstance Win32_ComputerSystem -ErrorAction SilentlyContinue).TotalPhysicalMemory) / 1GB)
$boot = @(
    @('[ ok ]', "host ............ $env:COMPUTERNAME"),
    @('[ ok ]', "system .......... $os"),
    @('[ ok ]', "processor ....... $($cpu -replace '\s+', ' ')"),
    @('[ ok ]', "memory .......... $ram GB")
)
$pointer = Join-Path $HOME '.imprint-home'
if (Test-Path $pointer) { $boot += ,@('[ ok ]', 'operator memory . imprinted') }
else { $boot += ,@('[ -- ]', 'operator memory . not yet imprinted') }
foreach ($b in $boot) {
    $tag = if ($b[0] -eq '[ ok ]') { $cyan } else { $dim }
    Write-Host -NoNewline "   $tag$($b[0])$reset "
    Type-Line $b[1] $grey 6
}
Write-Host ''
Type-Line '   STANDBY. Your agent is waiting for you.' $white 18
Write-Host ''
Write-Host "   ${grey}When you're ready, tell your agent:$reset  $red${bold}start$reset"
Write-Host "   ${dim}This window comes back while your agent works on a level, and closes when it hands back to you.$reset"
Write-Host ''
Set-Content $seenFile (Read-Log).Count       # anything older than the title screen counts as seen
$null = Wait-Close (Get-Hold 15)
Close-Out
