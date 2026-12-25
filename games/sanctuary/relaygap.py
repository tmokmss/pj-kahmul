import json
import os
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from relayjump import bomb, jump, keyboard, rows, run


def gap(c):
    z, j, h, d, t, g, k = c
    w = jump((z, j, h, t, g))
    for i in range(j + h + 1, j + h + d):
        w[2 * i] &= 191
        w[2 * i + 1] &= 191
    if k:
        w[2 * (j + 8) + 1] |= 2
        w[2 * (t - 1) + 1] |= 1
        for i in range(j + 9, t - 1, 2):
            w[i * 2] |= 128
            w[i * 2 + 1] |= 128
    assert keyboard(w) == w
    return w


def test(c):
    r = next(rows(run(gap(c)[:9730], False)))
    return bomb(r, 672, 200), bomb(r, 864, 184), -r[14], c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = list(
        product(
            [1, 3, 5],
            range(4794, 4798),
            [9],
            [4, 5, 6],
            range(4811, 4821),
            [4, 5, 6],
            [0, 1],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter(r[0] for r in out), out[:3])
    Path(".local/relaygap").write_text(json.dumps(out))
