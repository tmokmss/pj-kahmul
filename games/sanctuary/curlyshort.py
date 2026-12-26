import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlypulse import burst, fall, fast, keyboard, rows, run


def short(q):
    n, h, d, t = q
    z = (
        fall(1646, h)
        + (bytes([2, 0]) * d + burst(0)) * (n - 2)
        + bytes([2, 0]) * t
        + burst(0)
    )
    v = z + bytes([2, 0]) * (55 - 3 * n - h - d * (n - 2) - t) + fast[3850:]
    assert keyboard(v) == v
    return v


def test(q):
    v = short(q)
    k = len(v) - len(fast)
    r = next(rows(run(v[: k + 3850], False)))
    if r[2] != 737 or not r[-1].startswith("Running(901") or r[7] != 50:
        return
    result = []
    for i in (2139, 2138, 2137, 2136):
        u = bytearray(v)
        if i != 2139:
            u[k + 2 * i] ^= 3
        p = next(rows(run(u[: k + 4472], False)))
        if p[1] == 81:
            result.append([i, p[:11], next(rows(run(u, False)))[:15]])
    return [q, r[:11], result]


if __name__ == "__main__":
    jobs = [
        (n, h, d, t)
        for n, h, d, t in product(range(4, 8), range(8), range(3, 11), range(1, 12))
        if h + n <= 11 and 0 <= 55 - 3 * n - h - d * (n - 2) - t <= 12
    ]
    with ThreadPoolExecutor(4) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    ok = [p for p in out if p[2]]
    print(len(jobs), len(out), len(ok), ok[:1])
    Path("curlyshort.json").write_text(json.dumps(out) + "\n")
