import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from lidtrim import build, keyboard, old, rows, run
from run import encode

events = json.loads(Path("lidtrim-cases.json").read_text())[0][-1]
best = encode(Path("lidtrim.txt").read_text())
assert best == build(events)[: len(best)]


def damage(n):
    v = old[: 2 * 6092]
    if n:
        v[-2] |= 32
        v[-1] |= 16
        v += encode(f".{n} e")
    v += old[2 * 6092 : 2 * 6096]
    assert keyboard(v) == v
    return [r[:11] for r in rows(run(v)) if r[0] >= 6091]


def compare(c):
    start, menu, shoot = c
    b = old.copy()
    indices = [i for i in events if (i > 10000) == start]
    for i in reversed(indices):
        for t in [i + 1, i]:
            j = t * 2
            if shoot:
                b[j] |= 128 if start else 132
                b[j + 1] |= 128
            if menu:
                b[j] |= 32
                b[j + 1] |= 16
                b[j + 2 : j + 2] = encode(". e")
    assert keyboard(b) == b
    a = list(rows(run(b + bytes(200))))
    result = next(
        (
            r
            for r in a
            if r[16] == (1001 if start else 501) and r[0] > (10600 if start else 6000)
        ),
        None,
    )
    return c, result[:17] if result else None, a[-1][:8]


def drop(i):
    b = build([j for j in events if j != i])
    return i, next(rows(run(b, False)))[:8]


def seed(s):
    return [next(rows(run(b, False, seed=s)))[:8] for b in [old, best]]


if __name__ == "__main__":
    data = {"damage": {n: damage(n) for n in (0, 1, 10, 50)}}
    seeds = range(230001, 230065)
    with ThreadPoolExecutor(4) as pool:
        data["seeds"] = dict(zip(seeds, pool.map(seed, seeds)))
        data["controls"] = list(pool.map(compare, product([False, True], repeat=3)))
        data["drop"] = list(pool.map(drop, events))
    print(Counter((a[1], b[1]) for a, b in data["seeds"].values()))
    print([(c, q[2] if q else None, r[1:3]) for c, q, r in data["controls"]])
    print(Counter(tuple(r[1:3]) for _, r in data["drop"]))
    Path("lidcheck.json").write_text(json.dumps(data) + "\n")
