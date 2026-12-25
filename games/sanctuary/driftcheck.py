import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from driftcap import cap
from driftfall import base
from run import encode, rows, run

new = encode(Path("driftcap.txt").read_text())


def test(c):
    if isinstance(c, int):
        return c, *[
            [
                next(rows(run(b[: 2 * t], False, seed=c)))[:15],
                next(rows(run(b, False, seed=c)))[:8],
            ]
            for b, t in [(base, 1694), (new, 1688)]
        ]
    x, y, z = c
    a = cap(
        (
            (256, -50, 94854, 172032, 50, (359 + x, 391 + y, 15 + z, 423, 22)),
            605,
            617,
            10,
            645,
        )
    )
    b = cap(
        (
            (256, -50, 94854, 172032, 50, (359, 391, 15, 423, 22)),
            605 + x,
            617 + y,
            10 + z,
            645,
        )
    )
    if c == (0, 0, 0):
        assert a == new == b
    return c, *[next(rows(run(v, False)))[:8] for v in (a, b)]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timing = list(pool.map(test, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(test, range(179001, 179129)))
    for i in (1, 2):
        print(Counter(z[i][2] for z in timing if z[i][1] == 91))
    print(
        Counter(
            (x[0][1], y[0][1], x[0][2] - y[0][2], x[1][1], y[1][1]) for _, x, y in seeds
        )
    )
    Path("driftcheck.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
