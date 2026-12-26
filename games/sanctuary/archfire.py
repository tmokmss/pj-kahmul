import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from archlaunch import fly, winner
from keymap import keyboard
from run import rows, run
from select_run import compact


def fire(q):
    c, land, early, drop = q
    z = bytearray(fly(c)[: 2 * land] + winner[16000:])
    for i in range(land - early, land + 29):
        k = i - land
        x = 8 + 64 * (k in (0, drop)) + 128 * ((k + early) % 2 == 0)
        z[2 * i : 2 * i + 2] = bytes((x, x & 192))
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = fire(q)
    a = rows(run(z[: 2 * (q[1] + 40)]).split("@ 7990 ", 1)[1])
    r = next((t for t in a if re.search(r"\|322,1584,200,\d+,2\b", t[-1])), None)
    if r and r[2] < 2113:
        end = next(rows(run(z, False)))
        return [r[2], q, r[:15], end[:17]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert fire(((7735, 8, 7744, 7985), 8000, 7, 15)) == winner
    positions = {}
    for t, c, r in json.loads(Path("archlaunch-search.json").read_text()):
        if t < 2080:
            positions.setdefault((t, r[3], r[4]), (c, r[0]))
    jobs = [
        (c, i, d, h)
        for c, i in positions.values()
        for d, h in product(range(6, 11), [3, 8, 12, 14, 15, 16])
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    full = [r for r in out if r[3][1] == 91]
    print(len(jobs), len(out), len(full), out[:1])
    Path("archfire-search.json").write_text(json.dumps(out) + "\n")
    if full:
        Path("archfire.txt").write_text(
            compact(fire(min(full, key=lambda x: x[3][2])[1]))
        )
