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
    cut, last, aim, first = q
    z = bytearray(shoot((cut, first, 9783)))
    z[2 * (9732 - cut) + 1] = 0
    for k in range(9708, last + 1):
        i = 2 * (k - cut)
        z[i : i + 2] = bytes([z[i] & 127, z[i + 1] & 127])
        if (last - k) % 2 == 0:
            z[i] |= 128
            z[i + 1] |= 128
    for k in range(last + 1, 9732):
        i = 2 * (k - cut)
        z[i] &= 127
        z[i + 1] &= 127
    z[2 * (last - cut)] |= aim
    z[2 * (last + 1 - cut) + 1] |= 1
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = change(q)
    r = next(rows(run(z, False)))
    a = run(z[: 2 * 10154])
    hit = next(
        (
            t[2]
            for t in rows(a.split("@ 9750 ", 1)[1])
            if re.search(r"\|322,336,184,\d+,2\b", t[-1])
        ),
        None,
    )
    return [r[1], r[2], q, r[3:15], hit]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert test((0, 9730, 0, 9764))[-1] == 3022
    jobs = list(product([1, 2, 3], range(9724, 9760), [0, 4, 8], [9764, 9768]))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(pool.map(test, jobs), key=lambda x: (-x[0], x[1]))
    print(len(out), sum(x[0] == 91 for x in out), out[:2])
    Path("buteswitch-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == 91 and out[0][1] < 5882:
        Path("buteswitch.txt").write_text(compact(change(out[0][2])))
