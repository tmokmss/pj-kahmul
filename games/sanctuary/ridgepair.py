import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from ridgeentry import shoot
from run import rows, run
from select_run import compact

b = shoot((9130, 9137, 9141))


def tune(q):
    start, n, i, j = q
    z = bytearray(b)
    for k in range(start, start + n):
        z[2 * k] &= 127
        z[2 * k + 1] &= 127
    for k in {9759, 9779, i, j}:
        for m in (0, 1):
            z[2 * k + m] = (z[2 * k + m] & 127) | 128 * (k in (i, j))
    assert z == keyboard(z)
    return bytes(z)


def test(q):
    z = tune(q)
    a = list(rows(run(z[:20308]).split("@ 9780 ", 1)[1]))
    gates = [
        next((t[2] for t in a if re.search(rf"\|322,{x},184,\d+,2\b", t[-1])), None)
        for x in (368, 336)
    ]
    if not gates[1]:
        return
    r = next(rows(run(z, False)))
    return [-r[1], r[2], q, gates, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert tune((9700, 0, 9759, 9779)) == b
    jobs = list(
        product(
            list(range(9362, 9466, 12)) + list(range(9668, 9726, 4)),
            [2, 4, 8, 16],
            [9758, 9759, 9760],
            [9777, 9779, 9781],
        )
    )
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("ridgepair-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91 and out[0][1] < 5881:
        Path("ridgepair.txt").write_text(compact(tune(out[0][2])))
