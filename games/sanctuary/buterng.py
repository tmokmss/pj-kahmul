import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from buteangle import fire
from keymap import keyboard
from run import rows, run
from select_run import compact


def pause(q):
    cut, i, j, start, n = q
    z = bytearray(fire((cut, 9754, i, j)))
    for k in range(start - cut, start - cut + n):
        z[2 * k] &= 127
        z[2 * k + 1] &= 127
    assert z == keyboard(z)
    return bytes(z)


def test(q):
    z = pause(q)
    a = run(z[:20308]).split("@ 9800 ", 1)[1]
    hit = next(
        (t[2] for t in rows(a) if re.search(r"\|322,336,184,\d+,2\b", t[-1])), None
    )
    if hit is None:
        return
    r = next(rows(run(z, False)))
    return [q, hit, r[1], r[2]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert test((0, 9764, 9783, 9710, 0))[1] == 3022
    jobs = list(
        product(
            [1, 2, 3],
            [9764, 9765],
            [9782, 9783, 9785, 9787],
            list(range(9366, 9474, 10)) + list(range(9678, 9732, 4)),
            [4, 12],
        )
    )
    with ThreadPoolExecutor(3) as pool:
        out = sorted(
            filter(None, pool.map(test, jobs)), key=lambda x: (-x[2], x[3], x[1])
        )
    print(len(jobs), len(out), sum(x[2] == 91 for x in out), out[:2])
    Path("buterng-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][2] == 91 and out[0][3] < 5882:
        Path("buterng.txt").write_text(compact(pause(out[0][0])))
