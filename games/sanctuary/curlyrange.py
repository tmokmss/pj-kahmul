import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlyimpact import impact, k, keyboard, rows, run


def move(q):
    i, n, d, t = q
    v = bytearray(impact((17684, 1, 0)))
    for j in range(i, i + n):
        u = 2 * (j + k)
        v[u] = (v[u] & 252) | d
    for j in range(17802, 17802 + 3 * t, 3):
        u = 2 * (j + k)
        v[u : u + 6] = bytes([160, 144, 0, 0, 0, 8])
    assert keyboard(v) == v
    return v


def test(q):
    v = move(q)
    r = next(rows(run(v[: 2 * (17806 + k)], False)))
    if not r[7] or r[15] > 24:
        return
    p = next(rows(run(v + bytes(40), False)))
    return [-p[1], p[2], q, r[:19], p[:17]]


if __name__ == "__main__":
    jobs = list(product(range(17657, 17685), range(1, 10), [0, 2], [0, 1]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("curlyrange.json").write_text(json.dumps(out) + "\n")
