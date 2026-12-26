import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import rows, run
from salvoarc import base


def ledge(q):
    first, second, down = q
    v = bytearray(base[: 2 * 8242])
    for i in range(8199, 8242):
        fire = i in range(first, first + 16, 4) or i in range(second, second + 16, 4)
        x = 8 + 64 * (i in (8213, down)) + 128 * fire
        v[2 * i : 2 * i + 2] = bytes([x, x & 192])
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = ledge(q) + base[2 * 8242 : 2 * 8245]
    a = list(rows(run(v).split("@ 8210 ", 1)[1]))
    hit = next((r for r in a if re.search(r"\|322,1584,200,\d+,2\b", r[-1])), None)
    if hit:
        return [
            hit[2],
            q,
            hit[:15],
            next((r[0] for r in a if r[0] > 8215 and r[10] & 8), None),
        ]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product(range(8199, 8209), range(8216, 8231), range(8215, 8232))
        if q[1] >= q[0] + 16 and q[1] + 12 <= 8241
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("salvoledge.json").write_text(json.dumps(out) + "\n")
