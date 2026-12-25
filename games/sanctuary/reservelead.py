import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from reserveeye import reserve
from run import rows, run


def lead(c):
    j, t, h, d, p = c
    b = reserve(((j,), (0,)))
    for i in range(t, t + h):
        b[2 * i] = (d if i % 2 == p else 2) | (128 if i % 2 == p else 0)
    return b


def test(c):
    b = lead(c)
    r = next(rows(run(b[:19688], False)))
    if r[16] == 222:
        a = next(rows(run(b[:19688] + bytes([0, 1]), False)))
        e = next(rows(run(b, False)))
        return -e[1], e[2], a[14], r[3], r[15], c
    return 0, r[15], 0, r[3], r[16], c


if __name__ == "__main__":
    cases = [
        z
        for z in product([7, 10], range(9730, 9760), range(1, 13), [1, 2], range(2))
        if z[1] + z[2] <= 9761
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter((z[0], z[2]) for z in out), out[:1])
    Path(".local/reservelead").write_text(json.dumps(out))
