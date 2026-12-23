import array
import ctypes as C
import fcntl
import json
import os
import subprocess as sp
import sys
import tempfile
import termios
import time
from pathlib import Path

root = Path(__file__).resolve().parent / ".work"
cg = C.CDLL("/System/Library/Frameworks/CoreGraphics.framework/CoreGraphics")
cf = C.CDLL("/System/Library/Frameworks/CoreFoundation.framework/CoreFoundation")
cg.CGEventCreateKeyboardEvent.restype = C.c_void_p
cg.CGEventPostToPid.argtypes = [C.c_int, C.c_void_p]
cf.CFRelease.argtypes = [C.c_void_p]
codes = {
    "move_left": 123,
    "move_right": 124,
    "jump": 7,
    "interact": 14,
    "dash": 6,
    "punch": 8,
}


def press(pid, key, down):
    event = cg.CGEventCreateKeyboardEvent(None, codes[key], int(down))
    cg.CGEventPostToPid(pid, event)
    cf.CFRelease(event)


folder = Path(root, sys.argv[1]).resolve()
folder.mkdir(exist_ok=False)
route = json.loads(Path("routes/route.json").read_text())
frames = [set(b["held"]) for b in route for _ in range(b["ticks"])]
snap = set(map(int, sys.argv[2:]))


def processes():
    return {
        int(line.split()[0])
        for line in sp.check_output(
            ["ps", "-axo", "pid,command"], text=True
        ).splitlines()
        if str(root / "Godot.app/Contents/MacOS/Godot")
        + " --audio-driver Dummy --path "
        + str(root / "clean")
        in line
    }


with tempfile.TemporaryDirectory() as d:
    fifo = Path(d, "steps")
    os.mkfifo(fifo)
    rd = os.open(fifo, os.O_RDONLY | os.O_NONBLOCK)
    wr = os.open(fifo, os.O_WRONLY)

    def advance(cmd=b"c\n"):
        os.write(wr, cmd)
        pending = array.array("i", [1])
        start = time.monotonic()
        while True:
            fcntl.ioctl(rd, termios.FIONREAD, pending)
            if not pending[0]:
                break
            if time.monotonic() - start > 8:
                raise TimeoutError(t)
            time.sleep(0.0002)

    previous = processes()
    start = time.monotonic()
    sp.run(
        [
            "open",
            "-n",
            "--stdin",
            str(fifo),
            "--env",
            "HOME=" + str(root / "home"),
            "-a",
            str(root / "Godot.app"),
            "--args",
            "--audio-driver",
            "Dummy",
            "--path",
            str(root / "clean"),
            "--video-driver",
            "GLES2",
            "--resolution",
            "800x450",
            "--fixed-fps",
            "60",
            "--disable-vsync",
            "--debug",
            "--breakpoints",
            "res://objects/Transition.gd:30",
        ],
        check=True,
    )
    time.sleep(1)
    (pid,) = processes() - previous
    print("PID", pid, flush=True)
    held = set()
    recorder = None
    try:
        win = sp.check_output([root / "window", str(pid)], text=True).strip()
        print("window", win, flush=True)
        recorder = sp.Popen([sys.executable, "record.py", win, str(folder)])
        time.sleep(0.35)
        origin = time.monotonic()
        for t, nextkeys in enumerate(frames, 1):
            if nextkeys != held:
                advance(b"\n")
                for key in sorted(held ^ nextkeys):
                    press(pid, key, key in nextkeys)
                time.sleep(0.012)
                held = nextkeys
            if t in snap:
                advance(b"\n")
                time.sleep(0.08)
                sp.run(
                    [
                        "screencapture",
                        "-x",
                        "-o",
                        "-l",
                        win,
                        str(folder / f"{t:04}.png"),
                    ],
                    check=True,
                )
                print(t, round(time.monotonic() - start, 2), flush=True)
            if t == max(snap):
                break
            time.sleep(max(0, origin + t / 60 - time.monotonic()))
            advance()
        if max(snap) == 3290:
            os.write(wr, b"c\n" * 12)
            for index in range(16):
                time.sleep(0.62)
                sp.run(
                    [
                        "screencapture",
                        "-x",
                        "-o",
                        "-l",
                        win,
                        str(folder / f"end{index:02}.png"),
                    ],
                    check=True,
                )
    finally:
        if recorder:
            (folder / "stop").touch()
            recorder.wait(timeout=10)
        for k in held:
            press(pid, k, False)
        os.kill(pid, 15)
        os.close(wr)
        os.close(rd)
