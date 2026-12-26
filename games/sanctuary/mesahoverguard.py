import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahoveraim import aim, rows, run

v = aim(((11498, 11518, 11541, 11559), 0))


def guard(q):
    delay, i, n, phase = q
    z = bytearray(v[: 2 * (11573 + delay)] + v[2 * 11573 :])
    for k in range(i - n, 11691):
        f = 128 * (k >= i and k % 2 == phase)
        z[2 * k] = (z[2 * k] & 115) | f
        z[2 * k + 1] = (z[2 * k + 1] & 127) | f
    return bytes(z)


def test(q):
    z = guard(q)
    r = next(rows(run(z[: 2 * 11835], False)))
    if r[1] != 85 or r[7] < 22:
        return
    e = next(rows(run(z, False)))
    return [-e[1], e[2], q, r[:15], e[:17]]


if __name__ == "__main__":
    jobs = list(product(range(40, 44), range(11667, 11690), range(0, 12, 2), [0, 1]))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("mesahoverguard.json").write_text(json.dumps(out) + "\n")
