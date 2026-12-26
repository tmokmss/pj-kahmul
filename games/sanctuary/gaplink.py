import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gapcarry import v
from gapfire import fire
from run import rows, run
from select_run import compact

opts = [
    r[2] for r in json.loads(Path("gapfire-search.json").read_text()) if r[3][1] <= 988
]


def link(c):
    idx, delay, delta = c
    b = fire(opts[idx])
    t = 9370 + sum(opts[idx][2:]) + 1
    b[2 * t + 1] &= 253
    b[2 * (t + delay) + 1] |= 2
    return b[: 2 * (9434 + delta)] + v[2 * 9458 :]


def test(c):
    b = link(c)
    p = next(rows(run(b[: 2 * 9830], False)))
    h = [
        int(s.split(",")[3])
        for s in p[-1].split("|")
        if s.startswith(("322,368,", "322,336,"))
    ]
    if len(h) == 2 and max(h) <= 968:
        q = next(rows(run(b, False)))
        return [-q[1], q[2], c, p[:15], q[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(product(range(len(opts)), [0, 2, 4], [-3, 0, 3]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("gaplink-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("gaplink.txt").write_text(compact(link(out[0][2])))
