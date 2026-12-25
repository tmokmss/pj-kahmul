import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations, product
from pathlib import Path

from run import encode, rows, run

base = encode(Path("headcheck.txt").read_text()) + encode(".300")


def reserve(c):
    slots, methods = c
    b = bytearray(base)
    for j, m in zip(slots, methods, strict=True):
        i = 9761 + 4 * j
        if m == 0:
            b[2 * i] &= 127
        else:
            b[2 * i - 1] = 2
            b[2 * i + 1] = 1
            if m == 2:
                b[2 * i] = 129
    return b


def test(c):
    b = reserve(c)
    a = next(rows(run(b[:19688], False)))
    r = next(rows(run(b[:19688] + bytes([0, 1]), False)))
    if a[16] == 222:
        e = next(rows(run(b, False)))
        return -e[1], e[2], e[15], a[15], r[14], c
    return 0, a[15], a[16], 0, r[14], c


if __name__ == "__main__":
    cases = [
        (s, m)
        for n in range(3)
        for s in combinations(range(11), n)
        for m in product(range(3), repeat=n)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(
        len(out),
        Counter((z[0], z[4]) for z in out),
        out[:2],
        min((z for z in out if z[0] == 0), default=None),
    )
    Path(".local/reserveeye").write_text(json.dumps(out))
