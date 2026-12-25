import json
import os
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from driftheal import prefix
from driftheal import test as heal
from highjoin import base, join
from run import encode, rows, run

best = encode(Path("highjoin.txt").read_text())


def test(c):
    if isinstance(c, int):
        seed, _, used, entry, _, s = heal(c)
        head = encode(prefix + s)
        out = []
        for b, d in [(base, 0), (best, 21)]:
            v = head + b[6688:]
            if used is not None:
                t = len(head) + 2 * (4620 - 3344 - d)
                v = v[:t] + encode("l") + v[t + 434 :]
            a = next(rows(run(v[: len(head) + 2 * (342 - d)], False, seed=seed)))
            m = re.search(r"\|322,1648,56,(\d+),(\d+)", a[-1])
            end = next(rows(run(v, False, seed=seed)))
            out.append((a[:15], m.groups() if m else None, end[:8]))
        return seed, used, entry, *out
    x, y, z = c
    b = join((47 + x, 50 + y, 30 + z, 3548, 0))
    if c == (0, 0, 0):
        assert b == best
    return c, next(rows(run(b, False)))[:8]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(5) as pool:
        timing = list(pool.map(test, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(test, range(185001, 185129)))
    print(Counter(z[2] for c, z in timing if z[1] == 91))
    print(
        Counter((e[1], a[1] and a[1][1], b[1] and b[1][1]) for _, u, e, a, b in seeds)
    )
    for i in [3, 4]:
        print(Counter((s[i][2][1], s[i][2][3] // (512 * 400)) for s in seeds))
    Path("highmargin.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
