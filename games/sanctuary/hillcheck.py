import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from ceilingcheck import best
from hillrelease import fly
from run import encode, rows, run

new = encode(Path("hilltight.txt").read_text())
mid = encode(Path("hillrelease.txt").read_text())


def trial(c):
    if isinstance(c, int):
        return c, *[next(rows(run(b, False, seed=c)))[:8] for b in (best, mid, new)]
    x, y, z = c
    b = fly((2816 + x, 6 + y - x, 3 - y, 44 + z, 3 - z, 0))
    r = next(rows(run(b[:5814], False)))
    if "901," not in r[-1].split("|")[0]:
        return c, r[:8], None
    full = b[: 2 * (r[2] + 999)] + best[5812:]
    if c == (0, 0, 0):
        assert full == new
    return c, r[:8], next(rows(run(full, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timing = list(pool.map(trial, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(trial, range(165001, 165129)))
    print(Counter(x[2][2] for x in timing if x[2] and x[2][1] == 91))
    print(Counter(tuple(x[1] for x in z[1:]) for z in seeds))
    Path("hillcheck.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
