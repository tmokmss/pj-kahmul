import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlyimpact import k
from curlyvolley import keyboard, rows, run, volley

charged = volley((11155, 8, 3, 128))


def salvo(q):
    start, n, back = q
    v = bytearray(charged)
    v[2 * (k + 17687) + 1] &= 254
    v[2 * (k + start) + 1] |= 1
    v[2 * (k + 17775) + 1] &= 253
    v[2 * (k + 17700 + 3 * back) + 1] |= 2
    for i in range(17688 - n, 17688, 2):
        v[2 * (k + i)] |= 128
        v[2 * (k + i) + 1] |= 128
    assert keyboard(v) == v
    return v


def test(q):
    w = salvo(q)
    r = next(rows(run(w, False)))
    return [-r[1], r[2], q, r[:17]]


if __name__ == "__main__":
    jobs = list(product(range(17672, 17695), range(7), range(25, 34)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(p[0] == -91 for p in out), out[:1])
    Path("curlyeighth.json").write_text(json.dumps(out) + "\n")
