import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlymesafront import best, keyboard, rows, run


def line(q):
    i, j, g, release = q
    v = bytearray(best[:22350])
    for t in range(11115, 11145):
        jump = t < release or t >= 11121
        shot = t in (i, i + g) or (t <= j and t % 2 == 0)
        b = 64 * jump + 128 * shot
        v[2 * t : 2 * t + 2] = bytes([b + 1, b + 2 * (t == 11115) + (t == j)])
    assert keyboard(v) == v
    return v


def test(q):
    v = line(q)
    r = next(rows(run(v, False)))
    if not re.search(r"\|322,672,200,\d+,2\b", r[-1]):
        return
    a = list(rows(run(v)))
    t = next(r for r in a[11120:] if re.search(r"\|322,672,200,\d+,2\b", r[-1]))
    return [t[2], -r[14], q, t[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product(
            range(11120, 11133), range(11118, 11128), [4, 5, 6, 7], range(11116, 11121)
        )
        if q[0] > q[1]
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("curlyline.json").write_text(json.dumps(out) + "\n")
