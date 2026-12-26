import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from buteheight import change
from keymap import keyboard
from run import rows, run
from select_run import compact


def fire(q):
    cut, boost, i, j = q
    z = bytearray(change((cut, 9733, boost, i)))
    for k in {9783, j}:
        for m in (0, 1):
            a = 2 * (k - cut) + m
            z[a] = (z[a] & 127) | 128 * (k == j)
    assert z == keyboard(z)
    return bytes(z)


def test(q):
    z = fire(q)
    a = run(z[:20308]).split("@ 9800 ", 1)[1]
    t = list(rows(a))[-1]
    m = re.search(r"\|322,336,184,(\d+),(\d+)\b", t[-1])
    if not m or int(m[1]) == 1000:
        return
    r = next(rows(run(z, False)))
    return [q, list(map(int, m.groups())), t[2], r[1], r[2]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert test((0, 9754, 9764, 9783))[1][1] == 2
    jobs = list(
        product([1, 2], range(9753, 9759), range(9759, 9779, 2), range(9780, 9795, 2))
    )
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)), key=lambda x: (-x[3], x[4]))
    print(
        len(jobs),
        len(out),
        sum(x[1][1] == 2 for x in out),
        sum(x[3] == 91 for x in out),
        out[:2],
    )
    Path("buteangle-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][3] == 91 and out[0][4] < 5882:
        Path("buteangle.txt").write_text(compact(fire(out[0][0])))
