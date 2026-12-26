import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlycarry import best, keyboard, rows, run


def front(q):
    i, g, release, boost = q
    v = bytearray(best[: 2 * 11175])
    for j in range(11088, 11175):
        jump = 11107 <= j < release or boost <= j < 11145
        shot = j in (i, i + g) or (j >= boost and (j - boost) % 2 == 0)
        b = 64 * jump + 128 * shot
        v[2 * j : 2 * j + 2] = bytes([1 + b, b])
    assert keyboard(v) == v
    return v


def test(q):
    v = front(q)
    r = next(rows(run(v, False)))
    if r[12] != 3 or not re.search(r"\|322,672,200,\d+,2\b", r[-1]):
        return
    a = list(rows(run(v)))
    times = [
        next(
            (t[2] for t in a[11080:] if re.search(rf"\|322,{x},{y},\d+,2\b", t[-1])),
            9999,
        )
        for x, y in [(864, 184), (672, 200)]
    ]
    return [times, -r[14], q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(
        product(
            range(11088, 11112),
            [4, 5, 8],
            range(11110, 11120, 2),
            [11121, 11123, 11125],
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("curlymesafront.json").write_text(json.dumps(out) + "\n")
