import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from openburst import base
from run import rows, run


def head(c):
    t, h, e, w = c
    b = bytearray(base[:18498])
    for i in range(9208, 9249):
        b[2 * i] = (
            (4 if i < 9248 else 1)
            | (2 if i < e else 0)
            | (128 if i % 2 == 0 and i < 9248 else 0)
            | (64 if t <= i < t + h else 0)
        )
        if i >= w:
            b[2 * i + 1] = 0
    return b


def test(c):
    b = head(c)
    r = next(rows(run(b, False)))
    if "WaitTicks(900," in r[-1]:
        n = 9249 - (299 - int(r[-1].split(")")[0].split(",")[-1]))
        a = next(rows(run(b[: 2 * n] + bytes([0, 1]), False)))
        return n, a[14], a[3], a[4], a[7], c


if __name__ == "__main__":
    cases = list(
        product(
            range(9208, 9234),
            [1, 3, 6, 10, 16],
            range(9217, 9226, 2),
            [9219, 9231, 9239],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[0] for z in out), out[:2])
    Path(".local/headjump").write_text(json.dumps(out))
