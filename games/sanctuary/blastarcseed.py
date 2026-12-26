import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from blastarcfast import fast
from blastdrift import base
from keymap import keyboard
from run import rows, run
from select_run import compact

options = {}
for _, _, q, r, _ in json.loads(Path("blastarcfast-search.json").read_text())[1]:
    if r[2] == 2372:
        options.setdefault((tuple(q[0][0]), *q[0][1:], r[4], r[8]), q)


def control(q):
    i, t, h = q
    z = bytearray(base)
    for k in range(t, t + h):
        for j in [0, 1]:
            z[2 * k + j] &= 127
    return fast(list(options.values())[i]) + z[2 * 8085 :]


def test(q):
    v = control(q)
    r = next(rows(run(v, False)))
    if r[1] != 82 or r[2] < 3500:
        return [-r[1], r[2], q, r[:15]]


if __name__ == "__main__":
    jobs = [
        (i, t, h)
        for i in range(len(options))
        for t in range(9487, 9525, 2)
        for h in (1, 6, 13)
        if t + h < 9526
    ]
    print(len(options), len(jobs), flush=True)
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("blastarcseed-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        v = control(out[0][2])
        assert keyboard(v) == v
        Path("blastarcseed.txt").write_text(compact(v))
