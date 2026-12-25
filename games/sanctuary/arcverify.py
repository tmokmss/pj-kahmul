import json
import os
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from arcgate import arc
from arclane import hp
from run import encode, rows, run

b = encode(Path("arcgate.txt").read_text())


def trial(c):
    if isinstance(c, int):
        r = next(rows(run(b, False, seed=c)))
        return c, r[:8], hp(r) if r[1] == 82 else None
    j, h, t = c
    a = arc((5389 + j, 16 + h - j, 5416 + t))
    if c == (0, 0, 0):
        assert a == b
    r = next(rows(run(a, False)))
    return c, hp(r), r[7], r[14]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(6) as pool:
        timings = list(pool.map(trial, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(trial, range(169001, 169129)))
    print(Counter(r[1] for r in timings), Counter(r[1][1] for r in seeds))
    Path("arcverify.json").write_text(
        json.dumps({"timings": timings, "seeds": seeds}) + "\n"
    )
