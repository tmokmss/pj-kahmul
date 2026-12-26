import os
import struct
import subprocess
import sys
from pathlib import Path

from data import root

exe = root.parents[2] / "engine/target/release/doukutsu-rs"


def run(keys, trace=True, fast=True, seed=12345, base=None):
    env = dict(os.environ, CAVESTORY_DATA_DIR=str(base or root.parent), SEED=str(seed))
    env.pop("FAST", None)
    env.pop("TRACE", None)
    if fast:
        env["FAST"] = "1"
    if trace:
        env["TRACE"] = "1"
    return subprocess.check_output(
        [exe, "--server-mode", "--log-level", "error"],
        stderr=subprocess.PIPE,
        input=keys,
        cwd=root.parents[1],
        env=env,
        timeout=10 if fast else 1200,
    ).decode()


KEYS = "lrudmijspqxektob"


def encode(s):
    a = []
    for token in s.split():
        k = token.rstrip("0123456789")
        n = int(token[len(k) :] or 1)
        if not k or not set(k) <= set(KEYS + "f.") or n < 1:
            raise ValueError(token)
        b = sum(1 << KEYS.index(c) for c in k if c in KEYS)
        a.extend(b + (128 if "f" in k and z % 2 == 0 else 0) for z in range(n))
    return struct.pack(f"<{len(a)}H", *a)


def rows(out):
    for l in out.splitlines():
        if l.startswith("@ "):
            t = l.split(" ", 26)
            yield [*map(int, t[1:26]), t[26]]


def display(out, start=0, step=10):
    a = list(rows(out))
    for r in a:
        i, m, c, x, y, v, h, hp, f, inv, g, w, l, xp, am, b, act, bx, by = r[:19]
        if i >= start and ((i - start) % step == 0 or r == a[-1]):
            print(
                i,
                m,
                c,
                round(x / 8192, 2),
                round(y / 8192, 2),
                v,
                h,
                hp,
                f,
                inv,
                g & 15,
                f"{w}.{l}.{xp}.{am}",
                f"{b}:{act}@{bx // 512},{by // 512}" if b or act else "",
                r[25][:92],
            )


if __name__ == "__main__":
    s = sys.argv[1]
    if s.startswith("+"):
        s = Path("best.txt").read_text() + " " + s[1:]
    display(run(encode(s)), *map(int, sys.argv[2:]))
