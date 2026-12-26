import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gapcarry import carry, v
from gapfire import cases
from run import rows, run
from select_run import compact


def match(c):
    i, j, k, d, t = c
    return carry((i, j, k + d, 100))[: 2 * t] + v[2 * 9191 :]


def test(c):
    b = match(c)
    p = next(rows(run(b[: 2 * (c[-1] + 267)], False)))
    h = [
        int(s.split(",")[3])
        for s in p[-1].split("|")
        if s.startswith(("322,368,", "322,336,"))
    ]
    if len(h) != 2 or p[7] != 39:
        return
    q = next(rows(run(b, False))) if max(h) <= 968 else [0, 0, 0]
    return [-q[1], max(h), sum(h), c, h, p[:15], q[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = sorted(
        {
            (*z[1][:3], d, t)
            for z, d, t in product(cases, [7, 8, 9, 10, 11], range(9378, 9392))
            if z[0] < 3024 and z[2][7] == 39 and z[2][5] < -1200
        }
    )
    print(len(jobs), flush=True)
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(out), sum(r[0] != 0 for r in out), sum(r[0] == -91 for r in out), out[:1])
    Path("gapmatch-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        best = min((z for z in out if z[0] == -91), key=lambda z: z[-1][2])
        Path("gapmatch.txt").write_text(compact(match(best[3])))
