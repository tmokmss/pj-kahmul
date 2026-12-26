import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from snakeright import arm, base, rows, run

v = bytearray(arm((0, 1, 1, 0, 1)) + base[2 * 7410 :])
v[2 * 3615 + 1] = (v[2 * 3615 + 1] & 252) | 1
v[2 * 3621 + 1] = (v[2 * 3621 + 1] & 252) | 2
v[2 * 7797 + 1] &= 252
v[2 * 7787 + 1] |= 1


def shots(q):
    first, gap, skip, pause = q
    z = bytearray(v)
    for k in range(8186, 8241):
        t = k - first
        fire = 128 * (
            t >= 0
            and (
                t < skip * gap
                and t % gap == 0
                or t >= skip * gap + pause
                and (t - pause) % gap == 0
            )
        )
        z[2 * k] = z[2 * k] & 127 | fire
        if fire:
            z[2 * k] |= 8
        z[2 * k + 1] = z[2 * k + 1] & 127 | fire
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = shots(q)
    r = next(rows(run(z[: 2 * 8244], False)))
    if not re.search(r"\|322,1584,200,\d+,2\b", r[-1]):
        return
    a = list(rows(run(z[: 2 * 8244]).split("@ 8200 ", 1)[1]))
    hit = next(p for p in a if re.search(r"\|322,1584,200,\d+,2\b", p[-1]))
    return [hit[2], q, hit[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(product(range(8188, 8205), [2, 3, 4, 5], range(1, 6), range(6)))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("snakedouble.json").write_text(json.dumps(out) + "\n")
