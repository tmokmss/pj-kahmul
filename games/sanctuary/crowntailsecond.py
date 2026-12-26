import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crowntailcarry import carry, pts
from run import rows, run


def change(q):
    p, a, b = q
    n = p[0]
    v = bytearray(carry(p))
    for i in (14801, 14853):
        v[2 * (i - n) + 1] &= 252
    v[2 * (14801 + a - n) + 1] |= 1
    v[2 * (14853 + b - n) + 1] |= 2
    return bytes(v)


def test(q):
    n = q[0][0]
    v = change(q)
    t = 14880 - n
    r = next(rows(run(v[: 2 * t], False)))
    if r[16] != 222:
        return
    s = next(rows(run(v[: 2 * (15130 - n)], False)))
    if s[11] != 10 or s[14] < 9:
        return
    return [r[2], -s[14], q, s[:19], next(rows(run(v, False)))[:17]]


if __name__ == "__main__":
    jobs = list(product(pts, range(-4, 5, 2), range(-4, 5, 2)))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("crowntailsecond.json").write_text(json.dumps(out) + "\n")
