import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from ridgefire import base
from run import rows, run
from select_run import compact


def enter(z):
    return z[:13262] + z[13270:]


def shoot(q):
    end, i, j = q
    z = bytearray(base)
    for k in range(9120, 9147):
        fire = k in (i, j) or (k <= end and k % 2 == 0)
        z[2 * k] = (z[2 * k] & 127) + 128 * fire
        z[2 * k + 1] = (z[2 * k + 1] & 124) + 128 * fire + (k == i - 4)
    assert keyboard(z) == z
    return enter(z)


def test(q):
    z = shoot(q)
    a = list(rows(run(z[:18580]).split("@ 9160 ", 1)[1]))
    gates = [
        next((t[2] for t in a if re.search(rf"\|322,{x},{y},\d+,2\b", t[-1])), None)
        for x, y in ((864, 184), (672, 200))
    ]
    if not gates[1]:
        return
    r = next(rows(run(z, False)))
    return [-r[1], r[2], q, gates, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert shoot((9132, 9137, 9141)) == enter(base)
    jobs = [
        q
        for q in product(range(9120, 9135, 2), range(9125, 9141), range(9129, 9147))
        if q[0] < q[1] - 4 and 4 <= q[2] - q[1] <= 8
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("ridgeentry-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91 and out[0][1] < 5881:
        Path("ridgeentry.txt").write_text(compact(shoot(out[0][2])))
