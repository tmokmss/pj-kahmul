import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from archdash import dash
from keymap import keyboard
from run import rows, run
from select_run import compact


def aim(q):
    return shots(bytearray(dash(q[0])), q)


def shots(z, q):
    move, i, j = q
    for k in {9752, 9772, i, j}:
        for m in (0, 1):
            a = 2 * (k - move[0]) + m
            z[a] = (z[a] & 127) | 128 * (k in (i, j))
    assert z == keyboard(z)
    return bytes(z)


def test(q):
    return finish(aim(q), q)


def finish(z, q):
    a = list(rows(run(z[:20300]).split("@ 9770 ", 1)[1]))
    hits = [
        next((r[2] for r in a if re.search(rf"\|322,{x},184,\d+,2\b", r[-1])), None)
        for x in (368, 336)
    ]
    if hits[1]:
        r = next(rows(run(z, False)))
        return [-r[1], r[2], q, hits, r[:17]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    moves = [
        q
        for q, b, r, e in json.loads(Path("archdash-search.json").read_text())
        if e[4] == 39 and e[0] < 680 * 512 and q[0] >= 6
    ]
    jobs = list(product(moves, range(9751, 9759), range(9768, 9779)))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    Path("archfinish-search.json").write_text(json.dumps(out) + "\n")
    print(len(jobs), len(out), sum(x[0] == -91 for x in out), out[:1])
    if out and out[0][0] == -91:
        Path("archfinish.txt").write_text(compact(aim(out[0][2])))
