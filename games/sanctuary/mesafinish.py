import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from mesapause import offset, pause
from run import rows, run
from select_run import compact


def aim(q):
    move, i, j = q
    z = bytearray(pause(move))
    for k in {9749, 9768, i, j}:
        for m in (0, 1):
            a = 2 * (k + offset - move[2]) + m
            z[a] = (z[a] & 127) | 128 * (k in (i, j))
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = aim(q)
    a = list(rows(run(z[:20400]).split("@ 9796 ", 1)[1]))
    t = next((r[2] for r in a if re.search(r"\|322,336,184,\d+,2\b", r[-1])), None)
    if t:
        r = next(rows(run(z, False)))
        return [-r[1], r[2], q, t, r[:18]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(
        product(
            product([3, 5, 7], [32, 35], [4, 5, 6, 7]),
            range(9748, 9753),
            range(9765, 9773),
        )
    )
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("mesafinish-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("mesafinish.txt").write_text(compact(aim(out[0][2])))
