import os
import random
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run import rows, run
from select_run import compact
from slitshot import base


def drop(c):
    t, j, h, d = c
    b = bytearray(base[:10110])
    for i in range(4996, 5055):
        b[2 * i + 1] = int(i == t)
        b[2 * i] = (
            1
            | (64 if i < j or i >= j + h else 0)
            | (128 if i >= t and (i - t) % d == 0 else 0)
        )
    return b


def test(c):
    r = next(rows(run(drop(c), False)))
    m = re.search(r"\|322,864,184,(\d+),(\d+)", r[-1])
    if m:
        return int(m[1]), int(m[2]), r[12], r[14], r[7], r[2], c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    g = random.Random(1120)
    cases = [
        (
            g.randint(4997, 5034),
            g.randint(4997, 5036),
            g.randint(1, 25),
            g.randint(2, 5),
        )
        for _ in range(2100)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), Counter(z[1:3] for z in out), out[:1])
    Path(".local/slitdrop").write_text(repr(out))
    candidate = next(z for z in out if z[1:3] == (2, 3))
    Path("slitdrop.txt").write_text(compact(drop(candidate[-1])))
