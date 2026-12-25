import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from reserveeye import base
from run import rows, run


def face(c):
    first, count, a, h, p = c
    b = bytearray(base)
    for i in range(9753, 9844):
        b[2 * i + 1] = int(i == first - 1) + 2 * int(i == first + 4 * count - 3)
        if i < first or first + 4 * count - 2 <= i < first + 4 * count - 2 + h:
            fire = i % 2 == p
            b[2 * i] = (2 if fire else a) | (128 if fire else 0)
    return b


def check(c):
    b = face(c)
    r = next(rows(run(b[:19688], False)))
    if r[16] == 222:
        a = next(rows(run(b[:19688] + bytes([0, 1]), False)))
        e = next(rows(run(b, False)))
        return -e[1], e[2], -a[14], r[3], r[15], c
    return 0, r[15], 0, r[3], r[16], c


if __name__ == "__main__":
    cases = list(
        product(range(9757, 9768, 2), [9, 10], [0, 1, 2], range(0, 45, 3), [0, 1])
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(check, cases))
    print(len(cases), Counter((z[0], z[2]) for z in out), out[:2])
    Path(".local/reserveface").write_text(json.dumps(out))
