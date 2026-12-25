import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from openburst import base
from run import rows, run


def shot(c):
    t, k, h, e = c
    b = bytearray(base[:18498])
    for i in range(9218, 9249):
        b[2 * i + 1] = 0
        if i >= t and i < t + h:
            if (i - t) % k == 0:
                b[2 * i + 1] = 1
            if (i - t) % k == 2:
                b[2 * i + 1] = 2
        if i < 9248:
            b[2 * i] = 4 | (2 if i < e else 0) | (128 if i % 2 == 0 else 0)
    return b


def test(c):
    b = shot(c)
    r = next(rows(run(b, False)))
    if "WaitTicks(900," in r[-1]:
        n = 9249 - (299 - int(r[-1].split(")")[0].split(",")[-1]))
        if n < 9249:
            a = next(rows(run(b[: 2 * n] + bytes([0, 1]), False)))
            if a[11] != 10:
                a = next(rows(run(b[: 2 * n], False)))
                assert a[11] == 10
            return n, a[14], a[3], a[4], a[7], c


if __name__ == "__main__":
    cases = [
        c
        for c in product(
            range(9219, 9240, 2),
            [4, 6, 8, 10],
            [3, 7, 9, 11, 13, 15, 17, 19, 21],
            range(9218, 9228, 2),
        )
        if c[2] % c[1] == 3 and c[0] + c[2] <= 9248
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[0] for z in out), out[:2])
    Path(".local/headshot").write_text(json.dumps(out))
