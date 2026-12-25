import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run
from snackfall import base, fall

new = encode(Path("snackfall.txt").read_text())


def trial(c):
    if isinstance(c, int):
        return c, *[next(rows(run(b, False, seed=c)))[:8] for b in (base, new)]
    x, y, z = c
    b = fall((68 + x, 109 + y, 124 + z))[: len(new)]
    if c == (0, 0, 0):
        assert b == new
    return c, next(rows(run(b, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timing = list(pool.map(trial, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(trial, range(166001, 166129)))
    print(Counter(z[1][2] for z in timing if z[1][1] == 91))
    print(Counter(tuple(r[1] for r in z[1:]) for z in seeds))
    Path("snackcheck.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
