import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run
from shelfjet import base

b = encode(Path("shelfarm.txt").read_text())


def test(c):
    if isinstance(c, int):
        return c, *[next(rows(run(v, False, seed=c)))[:8] for v in (base, b)]
    x, y, z = c
    a = bytearray(b)
    for i in range(5258, 5321):
        a[2 * i] = (a[2 * i] & 191) | 64 * int(
            5261 + x <= i < 5270 + y or 5270 + y < i < 5317 + z
        )
    v = bytearray(b)
    for i in range(5334, 5351):
        v[2 * i] = (v[2 * i] & 191) | 64 * int(5337 + x <= i < 5342 + y or 5342 + y < i)
        v[2 * i + 1] = int(i == 5347 + z)
    if c == (0, 0, 0):
        assert a == v == b
    return c, *[next(rows(run(s, False)))[:8] for s in (a, v)]


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        checks = list(pool.map(test, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(test, range(192001, 192129)))
    for i in (1, 2):
        print(Counter(z[i][2] for z in checks if z[i][1] == 91))
    print(Counter((a[1], b[1]) for _, a, b in seeds))
    Path("shelfcheck.json").write_text(
        json.dumps({"checks": checks, "seeds": seeds}) + "\n"
    )
