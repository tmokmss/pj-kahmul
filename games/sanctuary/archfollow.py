import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from archskip import skip
from keymap import keyboard
from run import rows, run
from select_run import compact

choices = {}
for _, _, q, g, r, _ in json.loads(Path("archskip-search.json").read_text()):
    if q[1] in (1, 2) and r[7] == 39:
        choices.setdefault((q[1], g[0]), q)


def shoot(q):
    choice, i, j = q
    z = bytearray(skip(choice))
    for k in {9752, 9772, i, j}:
        for m in (0, 1):
            a = 2 * (k - choice[1]) + m
            z[a] = (z[a] & 127) | 128 * (k in (i, j))
    assert z == keyboard(z)
    return bytes(z)


def test(q):
    z = shoot(q)
    a = list(rows(run(z[:20320]).split("@ 9780 ", 1)[1]))
    hit = next((r[2] for r in a if re.search(r"\|322,336,184,\d+,2\b", r[-1])), None)
    if hit:
        end = next(rows(run(z, False)))
        return [-end[1], end[2], q, hit, end[:17]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(product(choices.values(), range(9750, 9758), range(9766, 9777)))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[0] == -91 for x in out), out[:1])
    Path("archfollow-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("archfollow.txt").write_text(compact(shoot(out[0][2])))
