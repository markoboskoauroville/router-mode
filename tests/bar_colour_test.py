#!/usr/bin/env python3
"""The resting menu-bar words are drawn in the kit orange #e9853b (Marko, 26.12.2026, v3); the warning is red.
Asks a built app (default: build, else /Applications; or give the .app path) for a pixel of the words it really draws.
Opens no window, makes no status item, touches no network. A build without the flag is never started: it would start the app."""
import pathlib, subprocess, sys
NAME = "Router Mode (Mantra)"
built = pathlib.Path(__file__).resolve().parent.parent / "build" / (NAME + ".app")
app = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else built if built.exists() else pathlib.Path("/Applications") / (NAME + ".app")
exe = app / "Contents/MacOS/RouterMode"
if b"--print-bar-colour" not in exe.read_bytes():
    sys.exit(f"FAIL: {app} has no --print-bar-colour (built before v3); not started")

def colour(*state):
    r = subprocess.run([str(exe), "--print-bar-colour", *state], capture_output=True, text=True, timeout=15)
    return r.stdout.strip() if r.returncode == 0 else f"exit {r.returncode}: {r.stderr.strip()}"

rest, warn = colour(), colour("warning")
if rest != "#e9853b":
    sys.exit(f"FAIL: resting menu-bar colour is {rest!r}, wanted #e9853b")
red = warn.startswith("#") and len(warn) == 7 and int(warn[1:3], 16) > 200 and int(warn[3:5], 16) < 110 and int(warn[5:7], 16) < 110
if not red:
    sys.exit(f"FAIL: the warning state is {warn!r}, wanted red")
print(f"PASS: resting menu-bar colour #e9853b, warning state {warn}")
