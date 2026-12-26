import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from volleyfinishcheck import fast, keyboard, rows, run


def spare(q):
    i, start, n, g, d = q
    v = bytearray(fast)
    v[2 * i] &= 127
    v[2 * i + 1] &= 127
    if i == 14359:
        for j in (14358, 14360):
            v[2 * j + 1] &= 252
    for j in range(start, start + n * g, g):
        v[2 * j] = (v[2 * j] & 67) | d
        v[2 * j + 1] |= 128
    assert keyboard(v) == v
    return v


def test(q):
    v = spare(q)
    r = next(rows(run(v[: 2 * 16695], False)))
    if r[16] != 222 or r[14] < 12 or r[2] != 4678:
        return
    e = next(rows(run(v + bytes(80), False)))
    return [-e[1], e[2], q, r[:17], e[:17]]


if __name__ == "__main__":
    jobs = []
    for i, first in [(14359, 14350), (16054, 16059)]:
        jobs.extend(
            product(
                [i], range(first, first + 30, 2), range(1, 8), [2, 4], [128, 132, 136]
            )
        )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("volleyspare.json").write_text(json.dumps(out) + "\n")
