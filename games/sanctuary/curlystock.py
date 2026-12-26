import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlyline import best, keyboard, line, rows, run


def stock(q):
    old, i, j = q
    v = bytearray(best if old else line((11130, 11124, 4, 11116)) + best[22350:])
    for t in [*range(11165, 11175), 11684, 11703]:
        v[2 * t] &= 127
        v[2 * t + 1] &= 127
    for t in (i, j):
        v[2 * t] |= 128
        v[2 * t + 1] |= 128
    assert keyboard(v) == v
    return v


def test(q):
    v = stock(q)
    r = next(rows(run(v[: 2 * 12060], False)))
    if not re.search(r"\|322,336,184,\d+,2\b", r[-1]):
        return
    p = next(rows(run(v[: 2 * 12698], False)))
    e = next(rows(run(v, False)))
    return [-e[1], -p[14], q, p[:17], e[:17]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(product((0, 1), range(11675, 11694), range(11694, 11713)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("curlystock.json").write_text(json.dumps(out) + "\n")
