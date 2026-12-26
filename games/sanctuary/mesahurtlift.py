import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahurteye import base
from run import rows, run


def lift(q):
    i, d, j, n = q
    v = bytearray(base)
    for k in range(i, j):
        v[2 * k] = (v[2 * k] & 252) | d
    for k in range(15351, 15380):
        b = 64 * (k >= j)
        v[2 * k] = v[2 * k] & 191 | b
        v[2 * k + 1] = v[2 * k + 1] & 191 | b
        if k == j:
            v[2 * k] = (v[2 * k] & 240) | 4
        if 15364 <= k < 15364 + n:
            v[2 * k] &= 127
            v[2 * k + 1] &= 127
    return bytes(v)


def test(q):
    v = lift(q)
    r = next(rows(run(v[: 2 * 15492], False)))
    if not r[7] or not r[9]:
        return
    e = next(rows(run(v, False)))
    return [-e[1], -e[16], -r[9], q, r[:17], e[:17]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(range(15339, 15360), [0, 1, 2], range(15352, 15366), [0, 10])
        if q[0] < q[2]
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("mesahurtlift.json").write_text(json.dumps(out) + "\n")
