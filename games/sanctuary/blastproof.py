import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastcheck import best
from blastjump import base
from run import encode, rows, run

new = encode(Path("blastjump.txt").read_text())


def test(c):
    if isinstance(c, int):
        return c, *[next(rows(run(v, False, seed=c)))[:8] for v in [best, base, new]]
    x, y, z = c
    v = bytearray(new)
    for i in range(5953, 6012):
        v[2 * i] = (v[2 * i] & ~64) + 64 * (
            5955 + x <= i < 5959 + y or 5960 + z <= i < 6010
        )
    if c == (0, 0, 0):
        assert v == new
    return c, next(rows(run(v + bytes(120), False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        checks = list(pool.map(test, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(test, range(210001, 210129)))
    print(Counter(x[2] for _, x in checks if x[1] == 91))
    print(Counter((x[1], y[1], z[1]) for _, x, y, z in seeds))
    Path("blastproof.json").write_text(
        json.dumps({"checks": checks, "seeds": seeds}) + "\n"
    )
