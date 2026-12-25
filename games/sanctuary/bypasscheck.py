import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from bypassrope import base, rope
from run import encode, rows, run

new = encode(Path("bypassrope.txt").read_text())


def test(c):
    if isinstance(c, int):
        return c, *[
            [
                next(rows(run(v[: 2 * t], False, seed=c)))[:15],
                next(rows(run(v, False, seed=c)))[:8],
            ]
            for v, t in [(base, 1669), (new, 1520)]
        ]
    x, y, z = c
    a = rope(([887, [1099 + x, 1, 0, 23 + y, 17 + z]], 19, 6))
    if c == (0, 0, 0):
        assert a == new
    return c, next(rows(run(a, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        checks = list(pool.map(test, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(test, range(195001, 195129)))
    print(Counter(r[2] for c, r in checks if r[1] == 91))
    print(
        Counter(
            (a[0][1], b[0][1], a[0][2] - b[0][2], a[1][1], b[1][1]) for _, a, b in seeds
        )
    )
    Path("bypasscheck.json").write_text(
        json.dumps({"checks": checks, "seeds": seeds}) + "\n"
    )
