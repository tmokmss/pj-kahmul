import json
import os
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from relaywait import keyboard, rows, run, wait
from run import encode
from speedlimits import v

w = wait(1)


def inspect(w):
    assert keyboard(w) == w
    a = list(rows(run(w)))
    bombs = {}
    for p in a[3200:6200]:
        for npc in p[-1].split("|"):
            if npc.startswith("322,"):
                _, x, y, _h, act = map(int, npc.split(","))
                if act == 2:
                    bombs.setdefault(f"{x},{y}", [p[0], p[2]])
    return {
        "bombs": bombs,
        "level": next((p[0] for p in a if p[11:13] == [10, 3]), None),
        "end": a[-1][:17],
        "events": [a[i][:15] for i in [4785, 4786, 4803, 5000, 6030] if i < len(a)],
    }


def window(c):
    b = w.copy()
    for i in [4780, 4819, 4823]:
        b[2 * i] &= 123
        b[2 * i + 1] &= 127
    for i, t in enumerate(c):
        b[2 * t] |= 132 if i == 0 else 128
        b[2 * t + 1] |= 128
    r = next(rows(run(b, False)))
    return c, r[1], r[2]


def unknown(s):
    return [next(rows(run(b, False, seed=s)))[:9] for b in (v, w)]


if __name__ == "__main__":
    assert w[: 2 * 10869] == encode(Path("relaywait.txt").read_text())
    os.environ["HAZARDS"] = "1"
    paths = {"old": v, "new": w}
    for i, j in [(4780, 4781), (4794, 4836), (5950, 5967)]:
        b = w.copy()
        if i == 5950:
            b[2 * i : 2 * j] = v[2 * (i + 2) : 2 * (j + 2)]
        else:
            b[2 * i : 2 * j] = v[2 * i : 2 * j]
        paths[str(i)] = b
    paths["horizontal"] = w.copy()
    paths["horizontal"][2 * 4780] &= 251
    data = {k: inspect(b) for k, b in paths.items()}
    print(
        [
            (k, z["level"], z["bombs"].get("672,200"), z["end"][:3])
            for k, z in data.items()
        ]
    )
    del os.environ["HAZARDS"]
    data["wait"] = [next(rows(run(wait(t), False)))[:9] for t in range(6)]
    with ThreadPoolExecutor(6) as pool:
        data["window"] = list(
            pool.map(
                window, product(range(4778, 4783), range(4817, 4822), range(4821, 4826))
            )
        )
        data["seeds"] = {
            s: r
            for s, r in zip(
                range(228001, 228065), pool.map(unknown, range(228001, 228065))
            )
        }
    print(
        Counter((s, t) for c, s, t in data["window"] if s == 91),
        Counter((a[1], b[1]) for a, b in data["seeds"].values()),
    )
    Path("relaycheck.json").write_text(json.dumps(data) + "\n")
