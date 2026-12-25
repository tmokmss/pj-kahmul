import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run
from stockaim import aim
from stockfinish import a, finish
from stocklift import lift

new = encode(Path("stockfinish.txt").read_text())
old = encode(Path("reservelast.txt").read_text())


def sample(c):
    if isinstance(c, int):
        return c, *[next(rows(run(b, False, seed=c)))[:8] for b in (old, new)]
    x, y, z = c
    (phase, j, h), t, width, p = a[1][-1]
    b = aim(((phase, j + x, h + y), t + z, width, p))
    b[21890:] = new[21890:]
    d = finish((1, 10953 + x, 34 + y, 2 + z))
    if c == (0, 0, 0):
        assert b == new == d[: len(new)]
    return c, *[next(rows(run(v, False)))[:8] for v in (b, d)]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timing = list(pool.map(sample, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(sample, range(177001, 177129)))
    (phase, j, h), t, width, p = a[1][-1]
    controls = []
    for b in [lift((phase, j, h)), aim(a[1][-1]), new]:
        controls.append(
            [
                r[:17]
                for r in rows(run(b))
                if r[0] in (9837, 10091, 10107, 10308, 10952, 10996)
                or not r[7]
                or r[1] == 91
            ]
        )
    for i in (1, 2):
        print(Counter(z[i][2] for z in timing if z[i][1] == 91))
    print(Counter((z[1][1], z[2][1]) for z in seeds))
    Path("stockcheck.json").write_text(
        json.dumps({"controls": controls, "timing": timing, "seeds": seeds}) + "\n"
    )
