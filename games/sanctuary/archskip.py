import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from archrange import fire
from keymap import keyboard
from run import rows, run
from select_run import compact


def skip(q):
    c, n = q
    z = fire(c)
    z = z[:18720] + z[18720 + 2 * n :]
    assert keyboard(z) == z
    return z


def test(q):
    z = skip(q)
    a = list(rows(run(z[:20300]).split("@ 9690 ", 1)[1]))
    gates = [
        next((t[2] for t in a if re.search(rf"\|322,{x},184,\d+,2\b", t[-1])), None)
        for x in (368, 336)
    ]
    r = next(rows(run(z, False)))
    return [-r[1], r[2], q, gates, a[35][:15], r[:17]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (q, 2670 - t)
        for t, q, r in json.loads(Path("archrange-search.json").read_text())
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(pool.map(test, jobs))
    print(
        len(jobs),
        sum(bool(r[3][1]) for r in out),
        sum(r[0] == -91 for r in out),
        out[:1],
    )
    Path("archskip-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        Path("archskip.txt").write_text(compact(skip(out[0][2])))
