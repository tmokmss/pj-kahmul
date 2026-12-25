import json
import os
import re
from ast import literal_eval
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run
from slitsalvo import salvo
from slitshot import base

new = encode(Path("slitsalvo.txt").read_text())


def trial(c):
    if isinstance(c, int):
        return c, *[next(rows(run(b, False, seed=c)))[:8] for b in (base, new)]
    x, y, z = c
    a = bytearray(new)
    a[2 * 5052] &= 127
    a[2 * (5052 + x)] |= 128
    for i in range(5058, 5063):
        a[2 * i] = (a[2 * i] & 191) | (64 if i >= 5060 + y else 0)
    a[2 * 5067 + 1] = 0
    a[2 * (5067 + z) + 1] = 1
    b = bytearray(new)
    b[2 * 5481] &= 127
    b[2 * (5481 + x)] |= 128
    b[2 * 5483 + 1] = 0
    b[2 * (5483 + y) + 1] = 2
    b[2 * 5486] &= 127
    b[2 * (5486 + z)] |= 128
    if c == (0, 0, 0):
        assert new == a == b[: len(new)]
    return c, *[next(rows(run(v, False)))[:8] for v in (a, b)]


def early(c):
    b = salvo(c)
    r = next(rows(run(b[: 2 * (3590 + 2269)], False)))
    return r[2], bool(re.search(r"\|322,336,184,\d+,2\b", r[-1]))


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timing = list(pool.map(trial, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(trial, range(168001, 168129)))
        os.environ["HAZARDS"] = "1"
        check = list(
            pool.map(
                early,
                [z[-1] for z in literal_eval(Path(".local/slitsalvo").read_text())],
            )
        )
    for i in (1, 2):
        print(Counter(z[i][2] for z in timing if z[i][1] == 91))
    print(Counter(tuple(r[1] for r in z[1:]) for z in seeds), Counter(check))
    Path("slitcheck.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds, "early": check}) + "\n"
    )
