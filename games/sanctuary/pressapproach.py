import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from blastpressaim import inputs
from keymap import keyboard
from run import rows, run
from select_run import compact


def alter(q):
    n, i, d = q
    z = bytearray(inputs[n])
    z[2 * i] = (z[2 * i] & 67) | d
    z[2 * i + 1] = (z[2 * i + 1] & 127) | (d & 128)
    return bytes(z)


def test(q):
    v = alter(q)
    r = next(rows(run(v[: 2 * 10992], False)))
    if r[16] == 501 and r[7] == 24:
        a = next(rows(run(v, False)))
        return [-a[1], a[2], q, r[:18], a[:15]]


if __name__ == "__main__":
    jobs = [
        (n, i, d)
        for n in [0, 2]
        for i in range(10342, 10564)
        for d in [0, 128, 132, 136]
        if inputs[n][2 * i] & 140 != d
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("pressapproach-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        v = alter(out[0][2])
        assert keyboard(v) == v
        Path("pressapproach.txt").write_text(compact(v))
