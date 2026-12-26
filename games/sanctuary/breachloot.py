import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from breachlaunch import launch
from keymap import keyboard
from run import rows, run

best = launch((9325, 1, 9327, 9351))


def loot(q):
    i, d = q
    v = bytearray(best)
    v[2 * i] = (v[2 * i] & 115) | d
    v[2 * i + 1] = (v[2 * i + 1] & 127) | (d & 128)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = loot(q)
    r = next(rows(run(v[: 2 * 9393], False)))
    if r[11:15] != [10, 3, 0, 26] or not re.search(r"\|322,864,184,\d+,2\b", r[-1]):
        return
    return [abs(r[3] - 524000), q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (i, d)
        for i, d in product(
            [*range(8390, 8501), *range(8750, 8870), *range(9070, 9348)],
            [0, 128, 132, 136],
        )
        if best[2 * i] & 140 != d
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("breachloot.json").write_text(json.dumps(out) + "\n")
