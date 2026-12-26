import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from shortfall import base, keyboard, rows, run


def splice(c):
    stop, delay, jump, divetime = c
    land = 7815 if stop < 7798 else 7814 if stop < 7802 else 7813
    b = bytearray()
    for i in range(stop, 7843):
        j = i - land
        boost = i == stop or j == 0 or jump <= j < jump + divetime
        b += bytes(
            [
                8
                + 64 * boost
                + 128 * (i >= land - delay and (i - land + delay) % 2 == 0),
                0,
            ]
        )
    return base[: 2 * stop] + keyboard(b) + base[2 * 7843 :]


def test(c):
    r = next(rows(run(splice(c)[: 2 * 7848], False)))
    m = re.search(r"\|322,1584,200,(\d+),(\d+)", r[-1])
    if m and m[2] == "2":
        return [int(m[1]), c, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(product(range(7794, 7805), range(5, 13), range(2, 19), [1, 9]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("rightfall-search.json").write_text(json.dumps(out) + "\n")
