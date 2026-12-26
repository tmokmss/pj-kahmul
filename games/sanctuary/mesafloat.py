import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahurteye import base
from run import rows, run


def coast(q):
    i, n, d = q
    v = bytearray(base[: 2 * 10147])
    for k in range(i, i + n):
        v[2 * k : 2 * k + 2] = bytes((65, 64))
    if d:
        k = i + n - 1
        v[2 * k : 2 * (k + 3)] = base[2 * 9889 : 2 * 10108]
    return bytes(v)


def test(q):
    r = next(rows(run(coast(q), False)))
    if r[7] < 37 or r[2] != 2899:
        return
    return [r[3], q, r[:15]]


if __name__ == "__main__":
    jobs = list(product(range(10108, 10126), range(1, 7), [0, 1]))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("mesafloat.json").write_text(json.dumps(out) + "\n")
