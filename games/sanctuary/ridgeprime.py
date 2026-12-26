import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from ridgefirst import keyboard, launch, rows, run
from select_run import compact

v = launch((7207, 7224, 7224))
base = v[:14476] + v[14478:]


def fire(q):
    i, d = q
    z = bytearray(base)
    z[2 * i] = (z[2 * i] & 115) | d
    z[2 * i + 1] = (z[2 * i + 1] & 127) | (d & 128)
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = fire(q)
    p = next(rows(run(z[:18362], False)))
    if p[11:13] != [10, 3] or p[7] < 47:
        return
    r = next(rows(run(z, False)))
    return [-r[1], r[2], q, p[:15], r[:17]]


if __name__ == "__main__":
    jobs = [
        (i, d)
        for i, d in product(
            [*range(8500, 8580), *range(8800, 8870), *range(9067, 9135)],
            (0, 128, 132, 136),
        )
        if base[2 * i] & 140 != d
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("ridgeprime-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("ridgeprime.txt").write_text(compact(fire(out[0][2])))
