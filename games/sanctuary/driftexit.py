import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from adaptive import live, pilot
from driftfall import base
from run import encode, rows, run
from select_run import compact

b = encode(Path("driftlate.txt").read_text())
prefix = compact(b[:3432])


def descend(r, actions):
    k = pilot(r, actions)
    if (
        k
        and 142 * 8192 < r[3] < 148.8 * 8192
        and r[7] <= 10
        and r[9] < 20
        and r[4] < 180 * 512
    ):
        prev = actions[-1]
        return (
            "r"
            + ("dj" if r[8] and ("j" not in prev or "d" in prev) else "")
            + ("s" if "s" not in prev else "")
        )
    return k


def test(seed):
    old = next(rows(run(base[:3388], False, seed=seed)))
    a = next(rows(run(b[:3338], False, seed=seed)))
    fixed = next(rows(run(b, False, seed=seed)))
    out = []
    for choose in (pilot, descend):
        s, r = live(prefix, choose, 2200, seed)
        final = None
        if r[1] == 82:
            keys = encode(s) + b[2 * 3344 :]
            final = next(rows(run(keys, False, seed=seed)))[:8]
        out.append([r[:8], final, s[len(prefix) :]])
    return seed, old[:8], a[:8], fixed[:8], *out


def timing(c):
    x, y, z = c
    t, h, u = 389 + x, 25 + y, 418 + z
    v = (
        b[:718]
        + encode(f"r{t - 359} rj{h}")[: 2 * (u - 359)]
        + encode("r") * max(0, u - t - h)
        + encode("uj12 r4 rjf61")
    )
    v = v[:904] + b[904:]
    if c == (0, 0, 0):
        assert v == b
    return c, next(rows(run(v, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        checks = list(pool.map(timing, product(range(-2, 3), repeat=3)))
        data = list(pool.map(test, range(182001, 182129)))
    print(Counter(r[2] for _, r in checks if r[1] == 91))
    print(
        Counter(
            (a[1], o[2] - a[2], f[1], r[0][1], e[0][1]) for _, o, a, f, r, e in data
        )
    )
    Path("driftexit.json").write_text(
        json.dumps({"timing": checks, "seeds": data}) + "\n"
    )
