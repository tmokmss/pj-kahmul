import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run
from seamfall import aligned

best = encode(Path("seamdoor.txt").read_text())


def test(c):
    if isinstance(c, int):
        return c, *[next(rows(run(v, False, seed=c)))[:8] for v in [aligned, best]]
    x, y, z = c
    v = bytearray(best)
    w = bytearray(best)
    for i in range(7454, 7493):
        v[2 * i] = 2 + 64 * (i < 7457 + x or 7459 + y <= i < 7489 + z or i >= 7490)
    for i in range(7488, 7535):
        w[2 * i] = 2 + 64 * (
            i < 7489 or 7490 + x <= i < 7506 + y or 7507 + y <= i < 7530 + z
        )
    if c == (0, 0, 0):
        assert v == w == best
    return c, *[next(rows(run(q, False)))[:8] for q in (v, w)]


if __name__ == "__main__":
    test((0, 0, 0))
    with ThreadPoolExecutor(5) as pool:
        checks = list(pool.map(test, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(test, range(206001, 206129)))
    print([Counter(r[j][2] for r in checks if r[j][1] == 91) for j in [1, 2]])
    print(Counter((x[1], y[1]) for _, x, y in seeds))
    Path("seamdoorcheck.json").write_text(
        json.dumps({"checks": checks, "seeds": seeds}) + "\n"
    )
