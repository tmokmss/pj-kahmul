import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from snakeright import arm, rows, run

v = bytearray(arm((1, 1, 1, 1, 1)))
v[2 * 1476 + 1] = 0
v[2 * 1477 + 1] &= 252
prefix = bytes(v[: 2 * 7404])


def flank(q):
    n, t, start, phase = q
    z = bytearray(prefix)
    for k in range(170):
        b = 64 * (k < n or k >= t)
        f = 128 * (k >= start and k % 2 == phase)
        z += bytes((1 | b | f, b | f))
    return bytes(z)


def test(q):
    z = flank(q)
    r = next(rows(run(z, False)))
    m = re.search(r"\|322,1792,136,(\d+),(\d+)", r[-1])
    if not m or int(m[1]) == 1000:
        return
    return [1000 - int(m[1]), q, r[:15], m[2]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product(range(9), range(2, 24), [30, 43, 50, 56], [0, 1])
        if q[0] < q[1]
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)), reverse=True)
    print(len(jobs), len(out), sum(t[3] == "2" for t in out), out[:1])
    Path("snakeflank.json").write_text(json.dumps(out) + "\n")
