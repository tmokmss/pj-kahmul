import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from reserveeye import base
from run import rows, run


def fall(c):
    mask, d, t = c
    b = bytearray(base)
    for j in range(4):
        if mask & (1 << j):
            i = 875 + j * 48
            b[2 * i] &= 127
            b[2 * (i + t)] |= 128
            b[2 * (i + t) - 1] = d
            b[2 * (i + t) + 1] = 3 - d
    return b


def test(c):
    b = fall(c)
    r = next(rows(run(b[:2100], False)))
    if r[13] == 41:
        a = next(rows(run(b, False)))
        return -a[1], a[15], a[2], r[14], c
    return 0, r[13], r[2], r[14], c


if __name__ == "__main__":
    cases = list(product(range(1, 16), [1, 2], range(-12, 6)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter((z[0], z[3]) for z in out), out[:2])
    Path(".local/reservefall").write_text(json.dumps(out))
