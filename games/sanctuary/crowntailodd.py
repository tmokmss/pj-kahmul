import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crowntailsecond import change, pts
from run import rows, run


def measure(q):
    n = q[0][0]
    v = bytearray(change(q)[: 2 * (14880 - n)])
    v[-1] |= 1
    r = next(rows(run(v, False)))
    assert r[11] == 10
    return [0 if r[16] == 222 else r[15], -r[14], q, r[:19]]


if __name__ == "__main__":
    jobs = list(product(pts, range(-3, 4), range(-3, 4)))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(measure, jobs))
    print(
        len(jobs),
        sum(t[0] == 0 for t in out),
        out[0],
        next((t for t in out if t[1] <= -9), None),
    )
    Path("crowntailodd.json").write_text(json.dumps(out) + "\n")
