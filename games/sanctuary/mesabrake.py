import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from mesafinish import aim, offset
from run import rows, run
from select_run import compact


def slow(q):
    shot, first, n = q
    z = bytearray(aim(((7, 35, 4), 9748, shot)))
    for k in range(first, first + n):
        i = 2 * (k + offset - 4)
        z[i] = (z[i] & 252) | 2
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = slow(q)
    r = next(rows(run(z[: 2 * (10975 + offset - 4)], False)))
    if r[16] == 501:
        a = next(rows(run(z, False)))
        return [-a[1], a[2], q, r[:17], a[:18]]
    return [0, r[15], q, r[:17], []]


if __name__ == "__main__":
    jobs = list(product(range(9769, 9773), range(10538, 10559), range(1, 7)))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] < 0 for r in out), sum(r[0] == -91 for r in out), out[:1])
    Path("mesabrake-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        Path("mesabrake.txt").write_text(compact(slow(out[0][2])))
