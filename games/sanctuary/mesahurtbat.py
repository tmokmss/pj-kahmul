import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahurteye import base
from run import rows, run


def bat(q):
    i, d, j, n = q
    v = bytearray(base)
    for k in range(i, i + 3):
        v[2 * k] = (v[2 * k] & 115) | (d if i == k else 0)
        v[2 * k + 1] = (v[2 * k + 1] & 127) | ((d & 128) if i == k else 0)
    for k in range(j, j + n):
        v[2 * k] &= 127
        v[2 * k + 1] &= 127
    return bytes(v)


def test(q):
    v = bat(q)
    r = next(rows(run(v[: 2 * 15492], False)))
    if not r[7] or not r[9]:
        return
    e = next(rows(run(v, False)))
    return [-e[1], -e[16], -r[9], q, r[:17], e[:17]]


if __name__ == "__main__":
    jobs = list(
        product(
            range(15342, 15364), [0, 128, 132, 136], range(15364, 15376, 2), [4, 10, 16]
        )
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("mesahurtbat.json").write_text(json.dumps(out) + "\n")
