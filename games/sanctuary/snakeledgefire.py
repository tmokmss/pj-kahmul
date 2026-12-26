import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from snakeflankcheck import arm, best, rows, run

entry = arm((0, 1, 1, 0, 1))[: 2 * 7404] + best[2 * 7404 : 2 * 7486]


def fire(q):
    jump, stop, phase = q
    v = bytearray(entry)
    for k in range(110):
        b = 64 * (k < jump or jump + 1 <= k < stop)
        d = 4 * (k == jump + 1)
        f = 128 * (k % 2 == phase and not d)
        v += bytes((1 | b | f | d, b | f))
    return bytes(v)


def test(q):
    z = fire(q)
    r = next(rows(run(z, False)))
    m = re.search(r"\|322,1792,136,(\d+),(\d+)", r[-1])
    if not m or int(m[1]) == 1000:
        return
    t = 9999
    if m[2] == "2":
        t = next(
            p[2]
            for p in rows(run(z).split("@ 7480 ", 1)[1])
            if re.search(r"\|322,1792,136,\d+,2\b", p[-1])
        )
    return [t, int(m[1]), q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    print(next(rows(run(entry, False)))[:15], flush=True)
    jobs = [q for q in product(range(1, 22), range(5, 38), [0, 1]) if q[0] + 1 < q[1]]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] < 9999 for t in out), out[:1])
    Path("snakeledgefire.json").write_text(json.dumps(out) + "\n")
