import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from reservewarm import warm
from run import encode, rows, run

base = warm((11, 5, 2, 3)) + encode(".80")


def shift(c):
    d, k, w = c
    b = base.copy()
    b[19605] = 0
    b[2 * (9802 + d) + 1] = 2
    for i in range(9802 + k, 9802 + k + w):
        b[2 * i] &= 127
    return b


def connect(c, t):
    return shift(c)[: 2 * t] + base[19688:]


def test(c):
    b = shift(c)
    r = next(rows(run(b[:19686], False)))
    if r[16] != 222:
        return
    lo, hi = 9810, 9843
    while hi - lo > 1:
        m = (lo + hi) // 2
        if next(rows(run(b[: 2 * m], False)))[16] == 222:
            hi = m
        else:
            lo = m
    b = connect(c, hi)
    ammo = next(rows(run(b[: 2 * hi] + bytes([0, 1]), False)))
    eye = next(rows(run(b[: 2 * (hi + 270)], False)))
    e = next(rows(run(b, False)))
    return -e[1], hi, -ammo[14], eye[7], eye[9], e[2], r[15], c


if __name__ == "__main__":
    cases = list(product(range(1, 14), range(0, 15, 2), [0, 1, 3, 5]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter((z[1], z[2], z[3]) for z in out), out[:1])
    Path(".local/stockphase").write_text(json.dumps(out))
