import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastarcjoin import arc
from blastdrift import base
from keymap import keyboard
from run import rows, run
from select_run import compact

prefix = arc((((7744, 7753, 1, 20), 8010, 7, 15), 7871, 7931, 8052, 6))


def edit(q):
    i, j, k = q
    v = bytearray(base)
    for t in {9557, 9576, 9588, 9590, 9592, i, j, k, k + 2, k + 4}:
        if t > 9592:
            continue
        for n in (2 * t, 2 * t + 1):
            v[n] = (v[n] & 127) | 128 * (t in (i, j, k, k + 2, k + 4))
    return prefix + v[2 * 8085 :]


def test(q):
    v = edit(q)
    r = next(rows(run(v, False)))
    if r[1] != 82 or r[2] < 3500:
        return [-r[1], r[2], q, r[:15]]


if __name__ == "__main__":
    jobs = list(product(range(9547, 9568), range(9569, 9584), [9584, 9586, 9588, 9590]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("blastarcend-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        v = edit(out[0][2])
        assert keyboard(v) == v
        Path("blastarcend.txt").write_text(compact(v))
