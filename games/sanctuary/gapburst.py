import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gapmatch import match
from run import rows, run
from select_run import compact


def burst(c):
    t, g, h, d = c
    b = bytearray(match((9100, 9142, 9153, 9, t)))
    b[2 * t : 2 * (t + 32)] = bytes([65, 64]) * 32
    for i in [t, t + g, t + g + h, *range(t + g + h + d + 1, t + 32, 2)]:
        b[2 * i] |= 128
        b[2 * i + 1] |= 128
    b[2 * (t + g + h + d) + 1] |= 2
    return b


def test(c):
    b = burst(c)
    p = next(rows(run(b[: 2 * (c[0] + 267)], False)))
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
    jobs = list(product(range(9379, 9389), range(4, 14), range(4, 13), range(1, 6)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(out), sum(r[0] != 0 for r in out), sum(r[0] == -91 for r in out), out[:1])
    Path("gapburst-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        best = min((z for z in out if z[0] == -91), key=lambda z: z[-1][2])
        Path("gapburst.txt").write_text(compact(burst(best[3])))
