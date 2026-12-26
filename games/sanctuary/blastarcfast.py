import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastarcjoin import arc
from blastdrift import base
from keymap import keyboard
from run import rows, run
from select_run import compact


def timing(c):
    v = arc((c, 7871, 7931, 8052, 6))
    a = rows(run(v[: 2 * 8050]).split("@ 8000 ", 1)[1])
    hit = next(r for r in a if re.search(r"\|322,1584,200,\d+,2\b", r[-1]))
    return hit[2] + 250 - (len(v) // 2 - hit[0] + hit[2])


def fast(q):
    c, j, t, f, h = q
    z = arc((c, j, t, f, 6))
    return (
        z[: 2 * (7990 + c[1] - 7803)]
        + (base[2 * 8000 : 2 * (8000 + h)] if h > 0 else b"")
        + z[2 * (7990 + c[1] - 7803 + max(0, -h)) :]
    )


def test(q):
    v = fast(q)
    r = next(rows(run(v, False)))
    if r[7] != 1 or r[9] != 128 or abs(r[4] - 104960) > 1024 or r[3] != 817456:
        return
    z = v + base[2 * 8085 :]
    a = next(rows(run(z, False)))
    return [-a[1], a[2], q, r[:15], a[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    inputs = [
        c
        for t, c, r in json.loads(Path("blastgrade-search.json").read_text())[1]
        if t <= 2125
    ]
    with ThreadPoolExecutor(5) as pool:
        sync = list(zip(inputs, pool.map(timing, inputs)))
    del os.environ["HAZARDS"]
    jobs = [
        (c, j, t, f, h)
        for (c, h), j, t, f in product(
            sync, range(7868, 7878, 2), range(7926, 7940), [8052, 8055]
        )
    ]
    print(len(jobs), sync[:3], flush=True)
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("blastarcfast-search.json").write_text(json.dumps([sync, out]) + "\n")
    if out and out[0][0] == -91:
        v = fast(out[0][2]) + base[2 * 8085 :]
        assert keyboard(v) == v
        Path("blastarcfast.txt").write_text(compact(v))
