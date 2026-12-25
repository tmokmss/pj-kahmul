import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from reservelast import last, old
from run import encode, rows, run

new = encode(Path("reservelast.txt").read_text())


def test(c):
    if isinstance(c, int):
        return c, *[next(rows(run(b, False, seed=c)))[:8] for b in [old, new]]
    x, y, z = c
    a = bytearray(new)
    for i, m in [(880, x), (928, y), (1040, z)]:
        a[2 * i - 1] = a[2 * i + 1] = 0
        a[2 * i] &= 127
        a[2 * (i + m) - 1] = 2
        a[2 * (i + m) + 1] = 1
        a[2 * (i + m)] |= 128
    b = last((1, 10963 + x, 34 + y, 1, 1))
    for i in range(10960, 10968):
        b[2 * i] = (b[2 * i] & 128) | (
            1 if i == 10963 + z else 2 if i == 10964 + z else 0
        )
    if c == (0, 0, 0):
        assert a == new == b[: len(new)]
    return c, *[next(rows(run(v, False)))[:8] for v in (a, b)]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timing = list(pool.map(test, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(test, range(175001, 175129)))
    controls = []
    for n in range(3):
        b = bytearray(new)
        for i in [1040, 1048][n:]:
            b[2 * i - 1] = b[2 * i + 1] = 0
            b[2 * i] &= 127
        controls.append(
            [
                n,
                *[
                    r[:17]
                    for r in rows(run(b))
                    if r[0] in (1050, 5080, 5420, 6330, 10964) or r[1] == 91
                ],
            ]
        )
    for j in (1, 2):
        print(Counter(z[j][2] for z in timing if z[j][1] == 91))
    print(Counter((a[1], b[1]) for _, a, b in seeds))
    Path("reservecheck.json").write_text(
        json.dumps({"controls": controls, "timing": timing, "seeds": seeds}) + "\n"
    )
