#!/usr/bin/env python3
"""Imprint dashboard: one local page for AI usage, this PC, the network and the memory.

Python 3.10+, standard library only, Windows. Listens on 127.0.0.1 only unless imprint.json sets "bind"
(the port comes from imprint.json too, default 8420). Reads the host map from hosts.json in the Imprint home.

  python server.py            start it
  python server.py --once     print one state snapshot as JSON and exit (for checks)

AI usage reads the sign-in files Claude Code (~/.claude/.credentials.json) and Codex
(~/.codex/auth.json) already keep on this PC, and asks each vendor's own usage endpoint.
Those endpoints are undocumented and can change; when one fails, its panel says why.
The tokens are sent only to the vendor that issued them.
"""
from __future__ import annotations

import argparse
import ctypes
import datetime as dt
import json
import os
import socket
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import memtool  # noqa: E402  (tools/memtool.py, beside this folder)

HOME = memtool.home()
CFG = memtool.config(HOME)
CLAUDE_DIR = Path.home() / ".claude"
CODEX_DIR = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)

lock = threading.Lock()
cpu_history: deque = deque(maxlen=90)
host_history: dict[str, deque] = {}
state = {"hosts": [], "services": [], "usage": {}, "usage_at": None}


# --------------------------------------------------------------------- this PC

class FILETIME(ctypes.Structure):
    _fields_ = [("lo", ctypes.c_ulong), ("hi", ctypes.c_ulong)]


class MEMSTATUS(ctypes.Structure):
    _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]


def _ft(f: FILETIME) -> int:
    return (f.hi << 32) | f.lo


def cpu_sampler() -> None:
    k32 = ctypes.windll.kernel32
    idle, kern, user = FILETIME(), FILETIME(), FILETIME()
    prev = None
    while True:
        k32.GetSystemTimes(ctypes.byref(idle), ctypes.byref(kern), ctypes.byref(user))
        now = (_ft(idle), _ft(kern), _ft(user))    # kernel time includes idle time
        if prev:
            di, dk, du = (now[i] - prev[i] for i in range(3))
            total = dk + du
            with lock:
                cpu_history.append(round(100 * (total - di) / total, 1) if total else 0.0)
        prev = now
        time.sleep(2)


def this_pc() -> dict:
    k32 = ctypes.windll.kernel32
    mem = MEMSTATUS(); mem.dwLength = ctypes.sizeof(MEMSTATUS)
    k32.GlobalMemoryStatusEx(ctypes.byref(mem))
    disks = []
    mask = k32.GetLogicalDrives()
    for i in range(26):
        if not mask & (1 << i):
            continue
        root = f"{chr(65 + i)}:\\"
        if k32.GetDriveTypeW(root) != 3:          # fixed disks only
            continue
        free, total = ctypes.c_ulonglong(), ctypes.c_ulonglong()
        if k32.GetDiskFreeSpaceExW(root, None, ctypes.byref(total), ctypes.byref(free)):
            disks.append({"drive": root[:2], "total": total.value, "free": free.value})
    k32.GetTickCount64.restype = ctypes.c_ulonglong
    with lock:
        hist = list(cpu_history)
    return {"name": os.environ.get("COMPUTERNAME", socket.gethostname()), "cpu": hist[-1] if hist else None,
            "cpu_history": hist, "cpus": os.cpu_count(), "mem_total": mem.ullTotalPhys,
            "mem_used": mem.ullTotalPhys - mem.ullAvailPhys, "disks": disks,
            "uptime_s": k32.GetTickCount64() // 1000}


# --------------------------------------------------------------------- network

def load_hosts() -> dict:
    p = HOME / "hosts.json"
    if not p.exists():
        return {"hosts": [], "services": []}
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except ValueError:
        return {"hosts": [], "services": [], "error": "hosts.json is not valid JSON"}


def probe_host(h: dict) -> dict:
    check = h.get("check") or {}
    ip = h.get("ip")
    started = time.perf_counter()
    up, how = False, ""
    if h.get("this"):
        up, how = True, "this PC"
    elif ip and check.get("tcp"):
        how = f"tcp {check['tcp']}"
        try:
            with socket.create_connection((ip, int(check["tcp"])), timeout=1.5):
                up = True
        except OSError:
            up = False
    elif ip:
        how = "ping"
        r = subprocess.run(["ping", "-n", "1", "-w", "900", ip], capture_output=True, text=True,
                           creationflags=NO_WINDOW)
        up = r.returncode == 0 and "TTL=" in r.stdout.upper()
    ms = round((time.perf_counter() - started) * 1000)
    key = h.get("id") or ip or h.get("name", "?")
    with lock:
        hist = host_history.setdefault(key, deque(maxlen=40))
        hist.append(1 if up else 0)
        history = list(hist)
    return {**{k: h.get(k) for k in ("id", "name", "ip", "kind", "always_on", "this", "role")},
            "up": up, "how": how, "ms": ms if up and not h.get("this") else None, "history": history}


def probe_service(s: dict) -> dict:
    started = time.perf_counter()
    try:
        req = urllib.request.Request(s["url"], headers={"User-Agent": "imprint-dashboard/1"})
        with urllib.request.urlopen(req, timeout=4) as r:
            code = r.status
    except urllib.error.HTTPError as exc:
        code = exc.code
    except Exception as exc:  # down, refused, timed out
        return {"name": s.get("name"), "url": s.get("url"), "up": False, "error": type(exc).__name__}
    return {"name": s.get("name"), "url": s.get("url"), "up": code < 500, "code": code,
            "ms": round((time.perf_counter() - started) * 1000)}


def network_loop() -> None:
    pool = ThreadPoolExecutor(max_workers=16)
    while True:
        m = load_hosts()
        hosts = list(pool.map(probe_host, m.get("hosts", [])))
        services = list(pool.map(probe_service, m.get("services", [])))
        with lock:
            state["hosts"], state["services"] = hosts, services
            state["map_error"] = m.get("error")
        time.sleep(20)


# --------------------------------------------------------------------- AI usage

def _ts(value):
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return dt.datetime.fromtimestamp(value, dt.timezone.utc).isoformat()
    return str(value)


def _json(url: str, headers: dict) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "imprint-dashboard/1", **headers})
    with urllib.request.urlopen(req, timeout=12) as r:
        return json.load(r)


def claude_usage() -> dict:
    creds = json.loads((CLAUDE_DIR / ".credentials.json").read_text(encoding="utf-8"))["claudeAiOauth"]
    if (creds.get("expiresAt") or 0) / 1000 < time.time():
        raise RuntimeError("sign-in token expired; opening Claude Code refreshes it")
    data = _json("https://api.anthropic.com/api/oauth/usage",
                 {"Authorization": f"Bearer {creds['accessToken']}", "anthropic-beta": "oauth-2025-04-20"})
    windows = []
    for key, label in (("five_hour", "5-hour session"), ("seven_day", "Weekly, all models"),
                       ("seven_day_opus", "Weekly, Opus"), ("seven_day_sonnet", "Weekly, Sonnet")):
        w = data.get(key)
        if w and w.get("utilization") is not None:
            windows.append({"label": label, "used": w["utilization"], "resets": _ts(w.get("resets_at"))})
    return {"plan": creds.get("subscriptionType"), "windows": windows}


def codex_usage() -> dict:
    tokens = json.loads((CODEX_DIR / "auth.json").read_text(encoding="utf-8"))["tokens"]
    data = _json("https://chatgpt.com/backend-api/wham/usage",
                 {"Authorization": f"Bearer {tokens['access_token']}",
                  "ChatGPT-Account-Id": tokens.get("account_id", ""), "originator": "codex_cli_rs"})
    limit = data.get("rate_limit") or {}
    windows = []
    for key in ("primary_window", "secondary_window"):
        w = limit.get(key)
        if w and w.get("used_percent") is not None:
            hours = round((w.get("limit_window_seconds") or 0) / 3600)
            label = {5: "5-hour window", 168: "Weekly"}.get(hours, f"{hours}-hour window")
            windows.append({"label": label, "used": w["used_percent"], "resets": _ts(w.get("reset_at"))})
    return {"plan": data.get("plan_type"), "windows": windows, "reached": bool(limit.get("limit_reached"))}


def usage_loop() -> None:
    while True:
        out = {}
        for name, fn in (("claude", claude_usage), ("codex", codex_usage)):
            try:
                out[name] = fn()
            except FileNotFoundError:
                out[name] = {"missing": True, "error": f"{name} isn't signed in on this PC"}
            except urllib.error.HTTPError as exc:
                prev = state["usage"].get(name) or {}
                out[name] = {**prev, "error": f"usage check returned HTTP {exc.code}"}
            except Exception as exc:
                prev = state["usage"].get(name) or {}
                out[name] = {**prev, "error": str(exc) if isinstance(exc, RuntimeError) else type(exc).__name__}
        with lock:
            state["usage"], state["usage_at"] = out, dt.datetime.now(dt.timezone.utc).isoformat()
        time.sleep(180)


# --------------------------------------------------------------------- comms

def comms(limit: int = 14) -> list[dict]:
    p = memtool.comms_dir() / "comms.log"
    if not p.exists():
        return []
    lines = p.read_text(encoding="utf-8", errors="replace").splitlines()[-limit:]
    out = []
    for line in lines:
        parts = line.split("\t", 2)
        if len(parts) == 3:
            out.append({"time": parts[0], "kind": parts[1], "text": parts[2]})
    return out


def snapshot() -> dict:
    with lock:
        net = {"hosts": state["hosts"], "services": state["services"], "map_error": state.get("map_error")}
        usage = {"agents": state["usage"], "checked": state["usage_at"]}
    try:
        mem = memtool.status(HOME)
    except Exception as exc:
        mem = {"error": str(exc)}
    return {"now": dt.datetime.now(dt.timezone.utc).isoformat(), "name": memtool.config(HOME).get("name", "Imprint"),
            "pc": this_pc(), "net": net, "usage": usage, "memory": mem, "comms": comms()}


# --------------------------------------------------------------------- web

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def send(self, code: int, body: bytes, ctype: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path in ("/", "/index.html"):
            self.send(200, (HERE / "index.html").read_bytes(), "text/html; charset=utf-8")
        elif path == "/api/state":
            self.send(200, json.dumps(snapshot()).encode(), "application/json")
        else:
            self.send(404, b"not found", "text/plain")


def main() -> int:
    ap = argparse.ArgumentParser(description="Imprint dashboard")
    ap.add_argument("--port", type=int, default=int(CFG.get("dashboard_port", 8420)))
    ap.add_argument("--once", action="store_true", help="print one snapshot and exit")
    a = ap.parse_args()
    threading.Thread(target=cpu_sampler, daemon=True).start()
    if a.once:
        m = load_hosts()
        state["hosts"] = [probe_host(h) for h in m.get("hosts", [])]
        state["services"] = [probe_service(s) for s in m.get("services", [])]
        usage_once = threading.Thread(target=usage_loop, daemon=True)
        usage_once.start()
        time.sleep(4)
        print(json.dumps(snapshot(), indent=2))
        return 0
    for fn in (network_loop, usage_loop):
        threading.Thread(target=fn, daemon=True).start()
    bind = CFG.get("bind", "127.0.0.1")     # see modules/remote-access.md before changing this
    server = ThreadingHTTPServer((bind, a.port), Handler)
    print(f"Imprint dashboard on http://{'localhost' if bind == '127.0.0.1' else bind}:{a.port}  (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
