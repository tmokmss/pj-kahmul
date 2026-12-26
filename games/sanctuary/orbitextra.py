import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitjet import base
from run import rows, run


def extra(q):
    i, n, d = q
    v = bytearray(base)
    v[2 * i - 1] |= 1
    v[2 * (i + n - 1) + 1] |= 2
    v[2 * i - 2] &= 127
    v[2 * i - 1] &= 127
    v[2 * i] = (v[2 * i] & 64) | 128 | d
    v[2 * i + 1] |= 128
    return bytes(v)


def test(q):
    v = extra(q)
    r = next(rows(run(v[:30640], False)))
    if r[16] < 400:
        return
    a = next(r for r in rows(run(v[:30642]).split("@ 15308 ", 1)[1]) if r[16] == 400)
    w = v[: 2 * a[0]] + v[30638:] + bytes(80)
    e = next(rows(run(w, False)))
    return [a[2], q, a[:17], e[:17]]


if __name__ == "__main__":
    jobs = list(product(range(15255, 15314), [1, 2, 3, 5, 7, 9], [1, 2, 4, 8]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("orbitextra.json").write_text(json.dumps(out) + "\n")
