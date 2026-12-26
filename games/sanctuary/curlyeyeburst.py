import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlyeye import keyboard, offset, rows, run, v


def burst(q):
    i, n, d = q
    k = 2 * (i + offset)
    w = bytearray(v[:k])
    for j in range(k, k + n * 2, 2):
        w += bytes([(v[j] & 67) | 160 | d, (v[j + 1] & 67) | 144, 0, 0, 0, 8])
    w += v[k + n * 2 :]
    assert keyboard(w) == w
    return w


def test(q):
    w = burst(q)
    k = offset + 2 * q[1]
    r = next(rows(run(w[: 2 * (17061 + k)], False)))
    if r[16] < 400 or r[2] != 5112:
        return
    p = next(rows(run(w, False)))
    return [-p[1], r[17], q, r[:19], p[:17]]


if __name__ == "__main__":
    jobs = list(product(range(16990, 17014), [1, 2, 3, 4, 6, 8], [0, 4, 8]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("curlyeyeburst.json").write_text(json.dumps(out) + "\n")
