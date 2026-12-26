import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import rows, run
from salvogem import gem
from select_run import compact

start = gem((8493, 0))


def pair(q):
    a, b, c = q
    v = bytearray(start)
    for i in range(9412, 9484):
        for k in [2 * i, 2 * i + 1]:
            v[k] = (v[k] & 127) + 128 * (i in (a, b) or (i >= c and (i - c) % 2 == 0))
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = pair(q)
    r = next(rows(run(v[: 2 * 9464], False)))
    if not re.search(r"\|322,672,200,\d+,2\b", r[-1]):
        return
    e = next(rows(run(v, False)))
    return [-e[1], e[2], q, r[:15], e[:17]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product(range(9412, 9422), range(9418, 9438), [9435, 9457, 9485])
        if q[1] - q[0] >= 4
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("salvopair-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("salvopair.txt").write_text(compact(pair(out[0][2])))
