<#
  RTCO Labs terminal: the title screen and comms channel for RTCOimprint.
  Run with no arguments: opens its own window (Windows Terminal if installed) and returns at once,
  so an agent can launch it without waiting. -Render draws in the current window.
  -Resume skips the "say start" prompt and replays recent messages (used when it reopens).
  After the title screen it shows every message the agent posts with `memtool.py say`
  (they're kept in %LOCALAPPDATA%\imprint\comms.log). Display only: it changes nothing else.
#>
param([switch]$Render, [switch]$Resume)

$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$self = Join-Path $here 'terminal.ps1'

if (-not $Render) {
    $shell = if (Get-Command pwsh -ErrorAction SilentlyContinue) { 'pwsh' } else { 'powershell' }
    $argList = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', "`"$self`"", '-Render')
    if ($Resume) { $argList += '-Resume' }
    if (Get-Command wt -ErrorAction SilentlyContinue) {
        Start-Process wt -ArgumentList (@('-F', '--title', '"RTCO LABS"', $shell) + $argList)
    } else {
        Start-Process $shell -ArgumentList $argList
    }
    return
}

# ---- render ----------------------------------------------------------------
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

# Braille art needs a font that has it (Windows Terminal's Cascadia does); old consoles get blocks.
$logoFile = if ($env:WT_SESSION) { 'logo-braille.txt' } else { 'logo-blocks.txt' }
$logo = Get-Content -Encoding UTF8 (Join-Path $here $logoFile)

function Pad([string]$s) {
    $w = 80
    try { $w = $Host.UI.RawUI.WindowSize.Width } catch { }
    $n = [Math]::Max(0, [int](($w - $s.Length) / 2))
    (' ' * $n) + $s
}
function Type-Line([string]$text, [string]$color, [int]$ms = 12) {
    Write-Host -NoNewline $color
    foreach ($ch in $text.ToCharArray()) { Write-Host -NoNewline $ch; Start-Sleep -Milliseconds $ms }
    Write-Host $reset
}

Clear-Host
Write-Host ''
$width = ($logo | Measure-Object -Property Length -Maximum).Maximum
foreach ($line in $logo) {
    $pad = Pad ($line.PadRight($width))
    Write-Host "$dim$pad$reset"
    Start-Sleep -Milliseconds 25
}
# second pass: light the mark from dim to full red, top to bottom
$top = [Console]::CursorTop - $logo.Count
for ($i = 0; $i -lt $logo.Count; $i++) {
    try { [Console]::SetCursorPosition(0, $top + $i) } catch { break }
    Write-Host "$red$bold$(Pad ($logo[$i].PadRight($width)))$reset"
    Start-Sleep -Milliseconds 30
}
Write-Host ''
Write-Host "$white$bold$(Pad 'R T C O   L A B S')$reset"
Write-Host "$grey$(Pad 'IMPRINT  //  OPERATOR SETUP KIT')$reset"
Write-Host ''

function Get-ImprintLines {
    $pointer = Join-Path $HOME '.imprint-home'
    if (-not (Test-Path $pointer)) {
        return @(@('[ -- ]', 'operator memory . not yet imprinted'),
                 @('[ -- ]', 'network map ..... not yet scanned'),
                 @('[ -- ]', 'dashboard ....... offline'))
    }
    $h = (Get-Content $pointer -Raw).Trim()
    $name = 'Imprint'; $port = 8420
    try { $cfg = Get-Content (Join-Path $h 'imprint.json') -Raw | ConvertFrom-Json; $name = $cfg.name; $port = $cfg.dashboard_port } catch { }
    $n = @(Get-ChildItem (Join-Path $h 'notes') -Filter *.md -ErrorAction SilentlyContinue).Count
    $out = @(,@('[ ok ]', "operator memory . $name, $n notes"))
    $hostsFile = Join-Path $h 'hosts.json'
    if (Test-Path $hostsFile) {
        $c = 0; try { $c = @((Get-Content $hostsFile -Raw | ConvertFrom-Json).hosts).Count } catch { }
        $out += ,@('[ ok ]', "network map ..... $c machines")
    } else { $out += ,@('[ -- ]', 'network map ..... not yet scanned') }
    $up = $false
    try { $t = New-Object Net.Sockets.TcpClient; $up = $t.ConnectAsync('127.0.0.1', [int]$port).Wait(300); $t.Close() } catch { }
    if ($up) { $out += ,@('[ ok ]', "dashboard ....... http://localhost:$port") }
    else     { $out += ,@('[ -- ]', 'dashboard ....... offline') }
    return $out
}

$os   = (Get-CimInstance Win32_OperatingSystem -ErrorAction SilentlyContinue).Caption
$cpu  = (Get-CimInstance Win32_Processor -ErrorAction SilentlyContinue | Select-Object -First 1).Name
$ram  = [Math]::Round(((Get-CimInstance Win32_ComputerSystem -ErrorAction SilentlyContinue).TotalPhysicalMemory) / 1GB)
$boot = @(
    @('[ ok ]', "host ............ $env:COMPUTERNAME"),
    @('[ ok ]', "system .......... $os"),
    @('[ ok ]', "processor ....... $($cpu -replace '\s+', ' ')"),
    @('[ ok ]', "memory .......... $ram GB")
)
$boot += Get-ImprintLines
foreach ($b in $boot) {
    $tag = if ($b[0] -eq '[ ok ]') { $cyan } else { $dim }
    Write-Host -NoNewline "   $tag$($b[0])$reset "
    Type-Line $b[1] $grey 6
}
Write-Host ''
Type-Line '   STANDBY. Your agent is waiting on the other screen.' $white 18
Write-Host ''
if (-not $Resume) {
    Write-Host "   ${grey}When you're ready, tell your agent:$reset  $red${bold}start$reset"
    Write-Host ''
}
Write-Host "   $dim--- comms channel open: your agent posts updates here. Close any time; it reopens when there's news. ---$reset"
Write-Host ''

# ---- comms: show what the agent posts with `memtool.py say` -----------------
$state = Join-Path $env:LOCALAPPDATA 'imprint'
New-Item -ItemType Directory -Force $state | Out-Null
$log = Join-Path $state 'comms.log'
if (-not (Test-Path $log)) { New-Item -ItemType File $log | Out-Null }
Set-Content -Path (Join-Path $state 'terminal.pid') -Value $PID

$styles = @{
    level = @($red,  '>>'); done = @($cyan, 'ok'); ask = @($white, '??')
    warn  = @($red,  '!!'); info = @($grey, '--')
}
function Show-Message([string]$raw) {
    # line format: 2026-01-01 12:00<TAB>kind<TAB>text
    $parts = $raw -split "`t", 3
    if ($parts.Count -lt 3) { return }
    $style = $styles[$parts[1]]; if (-not $style) { $style = $styles['info'] }
    $time = ($parts[0] -split ' ')[-1]
    Write-Host -NoNewline "   $dim$time$reset $($style[0])$bold$($style[1])$reset "
    $ms = if ($parts[1] -eq 'level') { 14 } else { 4 }
    Type-Line $parts[2] $style[0] $ms
    if ($parts[1] -in @('ask', 'level')) { try { [Console]::Beep(880, 120) } catch { } }
}

# replay this session's earlier messages quickly when the window is reopened
$seen = 0
if ($Resume) {
    $old = @(Get-Content -Encoding UTF8 $log)
    foreach ($m in ($old | Select-Object -Last 12)) {
        $p = $m -split "`t", 3
        if ($p.Count -eq 3) { Write-Host "   $dim$(($p[0] -split ' ')[-1]) .. $($p[2])$reset" }
    }
    $seen = $old.Count
    if ($old.Count) { Write-Host '' }
}
else { $seen = @(Get-Content -Encoding UTF8 $log).Count }

try { [Console]::CursorVisible = $true } catch { }
while ($true) {
    $all = @(Get-Content -Encoding UTF8 $log)
    if ($all.Count -gt $seen) {
        foreach ($m in $all[$seen..($all.Count - 1)]) { Show-Message $m }
        $seen = $all.Count
    }
    elseif ($all.Count -lt $seen) { $seen = $all.Count }   # log was cleared
    Start-Sleep -Milliseconds 700
}
