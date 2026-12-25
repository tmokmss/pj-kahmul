import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from reservecheck import new
from run import rows, run


def warm(c):
    mask, t, h, n = c
    b = bytearray(new)
    for i in [1040, 1048, 880, 928]:
        b[2 * i - 1] = b[2 * i + 1] = 0
        b[2 * i] &= 127
    for j in range(4):
        i = 875 + 48 * j
        b[2 * i] |= 128
        if mask & (1 << j):
            b[2 * i] &= 127
            b[2 * (i + t)] |= 128
            b[2 * (i + t - h) + 1] = 2
            b[2 * (i + t) + 1] = 1
    if n:
        b[2079] = 2
        b[2 * (1039 + n) + 1] = 1
    return b


def test(c):
    b = warm(c)
    a = next(rows(run(b[:2100], False)))
    if a[13] == 41:
        r = next(rows(run(b, False)))
        return -r[1], r[2], -a[14], c


if __name__ == "__main__":
    cases = list(product([3, 7, 11, 13, 14, 15], range(-9, 6), range(1, 7), range(5)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter((z[0], z[2]) for z in out), out[:2])
    Path(".local/reservewarm").write_text(json.dumps(out))
