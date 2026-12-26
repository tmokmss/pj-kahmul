import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from mesahandoff import move
from run import rows, run
from select_run import compact


def shoot(q):
    cut, i, j = q
    z = bytearray(move((9141, cut, 9692, 0)))
    for k in {9764, 9783, i, j}:
        for m in [0, 1]:
            a = 2 * (k - cut) + m
            z[a] = (z[a] & 127) | 128 * (k == i or k == j)
    return bytes(z)


def test(q):
    z = shoot(q)
    r = next(rows(run(z, False)))
    if r[1] != 82 or r[2] < 3450:
        return [-r[1], r[2], q, r[:19]]


if __name__ == "__main__":
    jobs = list(product(range(1, 4), range(9754, 9776), range(9776, 9796)))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("mesatiming-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        z = shoot(out[0][2])
        assert keyboard(z) == z
        Path("mesatiming.txt").write_text(compact(z))
