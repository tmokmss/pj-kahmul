import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from adaptive import live, pilot
from driftfall import base
from run import encode, rows, run
from select_run import compact

b = encode(Path("driftearly.txt").read_text())
prefix = compact(b[: 2 * 1720])


def test(seed):
    old = next(rows(run(base[:3388], False, seed=seed)))
    a = next(rows(run(b[:3346], False, seed=seed)))
    fixed = next(rows(run(b, False, seed=seed)))
    s, r = live(prefix, pilot, 2200, seed)
    final = None
    if r[1] == 82:
        keys = encode(s) + b[2 * 3348 :]
        final = next(rows(run(keys, False, seed=seed)))[:8]
    return seed, old[:8], a[:8], fixed[:8], r[:8], final, s[len(prefix) :]


def timing(c):
    x, y, z = c
    t, h, u = 389 + x, 23 + y, 414 + z
    v = (
        b[:718]
        + encode(f"r{t - 359} rj{h}")[: 2 * (u - 359)]
        + encode("r") * max(0, u - t - h)
        + encode("uj14 r4 rjf61")
    )
    v = v[:912] + b[912:]
    if c == (0, 0, 0):
        assert v == b
    return c, next(rows(run(v, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        checks = list(pool.map(timing, product(range(-2, 3), repeat=3)))
        data = list(pool.map(test, range(181001, 181065)))
    print(Counter(r[2] for _, r in checks if r[1] == 91))
    print(
        Counter(
            (a[1], o[2] - a[2], f[1], r[1], e and e[1]) for _, o, a, f, r, e, s in data
        )
    )
    Path("driftpilot.json").write_text(
        json.dumps({"timing": checks, "seeds": data}) + "\n"
    )
