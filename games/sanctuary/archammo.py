import json
import os
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from archsync import sync
from keymap import keyboard
from run import rows, run
from select_run import compact

samples = {}
for c, g, _ in json.loads(Path("archstatus.json").read_text()):
    if g[0]:
        samples.setdefault(tuple(g), c)
sources = list(map(sync, samples.values()))


def shoot(q):
    n, stop, gap = q
    z = bytearray(sources[n])
    for k in range(9093, 9124, 2):
        for m in range(2):
            z[k * 2 + m] = (z[k * 2 + m] & 127) + 128 * (k <= stop)
    for k in {9130, 9126 + gap}:
        for m in range(2):
            z[k * 2 + m] = (z[k * 2 + m] & 127) + 128 * (k == 9126 + gap)
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = shoot(q)
    a = run(z[: 2 * 9270]).split("@ 9220 ", 1)[1]
    r = next(
        (
            r
            for r in rows(a)
            if any(
                v.startswith("322,672,200,") and v.strip().endswith(",2")
                for v in r[-1].split("|")
            )
        ),
        None,
    )
    if not r or r[2] > 2670:
        return
    end = next(rows(run(z, False)))
    return [-end[1], end[2], q, r[:15], end[:17]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert shoot((0, 9119, 4)) == sources[0]
    jobs = list(product(range(len(sources)), range(9093, 9122, 2), range(4, 9)))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(
        list(samples.values()), len(jobs), len(out), Counter(r[0] for r in out), out[:1]
    )
    Path("archammo-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("archammo.txt").write_text(compact(shoot(out[0][2])))
