import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import rows, run
from select_run import compact
from wingfinal import final
from winglift import t

base = final((700, 1009, 1042, 1067))


def stock(c):
    start, n, d = c
    z = bytearray(base)
    for i in range(start, start + n):
        k = 2 * (t + 3 + i)
        z[k] = (z[k] & 3) | d | 128 * ((i - start) % 2 == 0)
        z[k + 1] = (z[k + 1] & 127) | (z[k] & 128)
    return bytes(z)


def test(c):
    z = stock(c)
    r = next(rows(run(z[: 2 * 15590], False)))
    if r[11] != 10 or r[14] < 8:
        return
    p = next(rows(run(z + bytes(200), False)))
    return [-p[1], p[2], c, r[:19], p[:19]]


if __name__ == "__main__":
    jobs = [
        (i, n, d)
        for i, n, d in product(range(441, 990, 4), [10, 25, 55, 100, 150], [0, 4, 8])
        if i + n <= 1007
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("wingstock-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91 and out[0][1] < 5886:
        z = stock(out[0][2]) + bytes(200)
        assert keyboard(z) == z
        end = next(r[0] for r in rows(run(z)) if r[1] == 91)
        Path("wingstock.txt").write_text(compact(z[: 2 * end]))
