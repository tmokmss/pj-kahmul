import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastdrift import base
from blastgrade import volley
from keymap import keyboard
from run import rows, run
from select_run import compact


def arc(q):
    c, j, t, f, w = q
    b = bytearray(base[2 * 7832 : 2 * 8085])
    for i in range(7855, 7945):
        x = (2 if i < t else 9) + 64 * (j <= i < j + 56 and i != j + 2) + 128 * (i % 2)
        b[2 * (i - 7832) : 2 * (i - 7831)] = bytes((x, x & 192))
    for i in range(8049, 8063):
        k = 2 * (i - 7832)
        b[k] = (b[k] & 191) | 64 * (i >= f and i != f + w)
        b[k + 1] = b[k] & 192
    return volley(c) + b


def test(q):
    v = arc(q)
    r = next(rows(run(v, False)))
    if r[7] != 1 or r[9] != 128:
        return
    z = v + base[2 * 8085 :]
    a = next(rows(run(z, False)))
    return [-a[1], a[2], q, r[:15], a[:15]]


if __name__ == "__main__":
    jobs = list(
        product(
            [((7745, 7753, 5, 16), 8013, 7, 15)],
            range(7865, 7878),
            range(7926, 7938),
            range(8049, 8056),
            [5, 6, 7],
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("blastarcjoin-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        v = arc(out[0][2]) + base[2 * 8085 :]
        assert keyboard(v) == v
        Path("blastarcjoin.txt").write_text(compact(v))
