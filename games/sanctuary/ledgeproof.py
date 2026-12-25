import json
import os
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from ledgekeep import keep, rows, run, v
from run import encode

c = [3475, 3466, [23, 10, 16, 9, 2], 1, 0]
b = encode(Path("ledgekeep.txt").read_text())
assert b == keep(c)[: len(b)]


def timing(x):
    s, j, f = x
    w = bytearray(b)
    for i in range(3317, 3391):
        k = 64 if 3319 + s <= i < 3366 + j or 3367 + j <= i < 3390 else 0
        w[2 * i] = (w[2 * i] & 191) | k
        w[2 * i + 1] = (w[2 * i + 1] & 191) | k
    for i in range(3420, 3450):
        k = 128 if i in [shots[0] + f, shots[1] + f] else 0
        w[2 * i] = (w[2 * i] & 127) | k
        w[2 * i + 1] = (w[2 * i + 1] & 127) | k
    assert keyboard(w) == w
    if x == (0, 0, 0):
        assert w == b
    return w


shots = [i for i in range(3420, 3450) if b[2 * i] & 128]


def test(x):
    p = next(rows(run(timing(x) + bytes(120), False)))
    return x, p[:8]


def seed(s):
    return [next(rows(run(w, False, seed=s)))[:9] for w in (v, b)]


def inspect(w):
    a = list(rows(run(w)))
    bombs = {}
    for p in a[3400:6100]:
        for entry in p[-1].split("|"):
            if entry.startswith("322,") and entry.strip().endswith(",2"):
                bombs.setdefault(entry.split(",")[1], p[:11])
    return {"bombs": bombs, "steps": [r[:11] for r in a[3364:3375]], "end": a[-1][:9]}


if __name__ == "__main__":
    print(shots)
    seeds = range(232001, 232065)
    with ThreadPoolExecutor(5) as pool:
        data = {
            "timing": list(pool.map(test, product(range(-2, 3), repeat=3))),
            "seeds": dict(zip(seeds, pool.map(seed, seeds))),
        }
    print(
        Counter(p[2] for x, p in data["timing"] if p[1] == 91),
        Counter((p[1], q[1]) for p, q in data["seeds"].values()),
    )
    os.environ["HAZARDS"] = "1"
    data["compare"] = {
        k: inspect(w)
        for k, w in [
            ("old", v),
            ("new", b),
            ("later", timing((6, 0, 0))),
            ("early", timing((-1, 0, 0))),
        ]
    }
    print(
        [
            (k, d["end"][:3], d["bombs"].get("1648", [0])[0])
            for k, d in data["compare"].items()
        ]
    )
    Path("ledgeproof.json").write_text(json.dumps(data) + "\n")
