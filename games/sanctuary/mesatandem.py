import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from mesaband import adjust, offset
from run import rows, run
from select_run import compact


def tandem(q):
    n, delay, skip, first, second = q
    z = bytearray(adjust((n, delay, skip, 258039)))
    for k in {9749, 9768, first, second, 10341}:
        for m in (0, 1):
            i = 2 * (k + offset - skip) + m
            z[i] = (z[i] & 127) + 128 * (k in (first, second, 10341))
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = tandem(q)
    a = list(rows(run(z[:20400]).split("@ 9790 ", 1)[1]))
    hit = next((r[2] for r in a if re.search(r"\|322,336,184,\d+,2\b", r[-1])), None)
    if hit:
        e = next(rows(run(z, False)))
        return [-e[1], e[2], q, hit, e[:18]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (n, w, s, i, j)
        for (n, s), w, i, j in product(
            [(0, 7), (0, 8), (3, 7)],
            range(10, 21, 2),
            range(9747, 9754),
            range(9764, 9774),
        )
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("mesatandem-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("mesatandem.txt").write_text(compact(tandem(out[0][2])))
