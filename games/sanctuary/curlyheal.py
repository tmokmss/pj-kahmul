import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlydevil import base, keyboard, offset, rows, run


def shift(q):
    i, j, k = q
    v = bytearray(base)
    for t in range(i, j):
        u = 2 * (offset + t)
        v[u] = (v[u] & 252) | 1
    for t in range(16897, 16897 + k):
        v[2 * (offset + t)] |= 1
    return bytes(v)


def test(q):
    v = shift(q)
    r = next(rows(run(v[: 2 * (16914 + offset)], False)))
    if not r[9] or r[7] < 14:
        return
    p = next(rows(run(v[: 2 * (17061 + offset)], False)))
    return [-r[7], -p[16], q, r[:15], p[:19]]


if __name__ == "__main__":
    jobs = {}
    for q in product(range(16858, 16886), range(16869, 16886), range(6)):
        if q[0] < q[1]:
            v = shift(q)
            assert keyboard(v) == v
            jobs[v[2 * (16858 + offset) : 2 * (16903 + offset)]] = q
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs.values())))
    print(len(jobs), len(out), sum(x[0] <= -18 for x in out), out[:1])
    Path("curlyheal.json").write_text(json.dumps(out) + "\n")
