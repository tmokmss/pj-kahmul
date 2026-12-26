import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlyend import end, keyboard, offset, rows, run

base = end((2, 17682, 66, 17689))
k = offset + 2


def impact(q):
    i, n, d = q
    v = bytearray(base)
    for j in range(i, i + n):
        t = 2 * (k + j)
        v[t] = (v[t] & 112) | d
        v[t + 1] = (v[t + 1] & 127) | (d & 128)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    w = impact(q)
    p = next(rows(run(w[: 2 * (17806 + k)], False)))
    if not p[7]:
        return
    return [p[15], q, p[:19]]


if __name__ == "__main__":
    jobs = {}
    for q in product(
        range(17684, 17700), range(1, 10), [0, 1, 2, 128, 129, 130, 132, 136]
    ):
        if q[0] + q[1] > 17700:
            continue
        w = impact(q)
        if w != base:
            jobs[w[2 * (k + 17684) : 2 * (k + 17700)]] = q
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs.values())))
    print(len(jobs), len(out), out[:1])
    Path("curlyimpact.json").write_text(json.dumps(out) + "\n")
