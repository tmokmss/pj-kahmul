import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahurtpair import pair
from run import rows, run

base = pair((9603, 1, 9971, 9990))


def eye(q):
    i, d = q
    v = bytearray(base)
    if d < 4:
        v[2 * i] = (v[2 * i] & 252) | d
    else:
        v[2 * i] ^= d
        v[2 * i + 1] ^= d
    return bytes(v)


def test(q):
    v = eye(q)
    r = next(rows(run(v, False)))
    if r[2] <= 5092:
        return
    return [-r[1], -r[2], q, r[:17]]


if __name__ == "__main__":
    jobs = [
        q for q in product(range(15330, 15492), [0, 1, 2, 64, 128]) if eye(q) != base
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("mesahurteye.json").write_text(json.dumps(out) + "\n")
