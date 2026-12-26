import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlystock import best, keyboard, rows, run


def volley(q):
    start, n, g, d = q
    v = bytearray(best)
    v[2 * (start - 1) + 1] |= 2
    v[2 * 11198 + 1] &= 253
    for i in range(start, 11190):
        k = 2 * i
        f = i - start < n * g and (i - start) % g == 0
        v[k] = (v[k] & 67) | (d if f else 0)
        v[k + 1] = (v[k + 1] & 127) | (128 if f else 0)
    assert keyboard(v) == v
    return v


def test(q):
    v = volley(q)
    r = next(rows(run(v[: 2 * 12060], False)))
    if not re.search(r"\|322,336,184,\d+,2\b", r[-1]):
        return
    p = next(rows(run(v[: 2 * 12698], False)))
    e = next(rows(run(v, False)))
    return [-e[1], -p[14], q, p[:17], e[:17]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(product(range(11155, 11166), range(2, 11), [2, 3, 4], [128, 132, 136]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("curlyvolley.json").write_text(json.dumps(out) + "\n")
