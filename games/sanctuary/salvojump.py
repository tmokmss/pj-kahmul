import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import rows, run
from salvoarc import base
from salvoslope import slope
from select_run import compact


def jump(q):
    n, delay, j, t = q
    v = bytearray(slope((8212, n, 0, 8227))[:-2] + base[2 * 8242 :])
    for i in range(8241, 8241 + delay):
        v[2 * i] &= 252
    for i in range(8270, 8281):
        x = 64 * (i >= j and i != t)
        for k in [2 * i, 2 * i + 1]:
            v[k] = (v[k] & 191) | x
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = jump(q)
    r = next(rows(run(v[: 2 * 8494], False)))
    if r[7] != 1 or r[9] != 128:
        return
    e = next(rows(run(v, False)))
    return [-e[1], abs(r[3] - 817456), q, r[:15], e[:16]]


if __name__ == "__main__":
    jobs = [
        (n, d, j, j + l)
        for n, d, j, l in product(
            [10, 12, 14], range(1, 9), range(8270, 8279), range(1, 5)
        )
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:2])
    Path("salvojump.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("salvojump.txt").write_text(compact(jump(out[0][2])))
