import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from mesatiming import shoot
from run import rows, run
from select_run import compact


def change(q):
    cut, jump, boost, first = q
    z = bytearray(shoot((cut, first, 9783)))
    for k in range(9725, 9765):
        for m in (0, 1):
            i = 2 * (k - cut) + m
            z[i] = (z[i] & 191) | 64 * (k >= jump and k != boost - 1)
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = change(q)
    a = run(z[:20308]).split("@ 9750 ", 1)[1]
    states = list(rows(a))
    hit = next(
        (t[2] for t in states if re.search(r"\|322,336,184,\d+,2\b", t[-1])), None
    )
    r = next(rows(run(z, False)))
    return [q, hit, states[q[3] - q[0] - 9750][3:5], r[1], r[2]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert change((0, 9733, 9754, 9764)) == shoot((0, 9764, 9783))
    assert test((0, 9733, 9754, 9764))[1] == 3022
    jobs = list(product(range(1, 4), range(9726, 9741), range(9745, 9765), [9764]))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(pool.map(test, jobs), key=lambda x: (-x[3], x[4]))
    print(len(out), sum(bool(x[1]) for x in out), sum(x[3] == 91 for x in out), out[:2])
    Path("buteheight-search.json").write_text(json.dumps(out) + "\n")
    if out[0][3] == 91 and out[0][4] < 5882:
        Path("buteheight.txt").write_text(compact(change(out[0][0])))
