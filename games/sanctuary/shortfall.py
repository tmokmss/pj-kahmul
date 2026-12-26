import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run

base = encode(Path("firstcoast.txt").read_text())


def splice(c):
    start, jump, repeat, duration = c
    v = bytearray(base[: 2 * 7802])
    for i in range(7802, 7843):
        j = i - 7813
        boost = (
            i == 7804
            or j >= 0
            and (j == 0 or (j >= jump and (j - jump) % repeat < duration))
        )
        v += bytes(
            [
                8
                + (i < 7804)
                + 64 * boost
                + 128 * (i >= start and (i - start) % 2 == 0),
                0,
            ]
        )
    return keyboard(v) + base[2 * 7843 :]


def test(c):
    v = splice(c)
    a = rows(run(v[: 2 * 7845], False))
    hit = next((r for r in a if re.search(r"\|322,1584,200,\d+,2\b", r[-1])), None)
    if hit:
        return [hit[2], c, hit[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (s, j, r, d)
        for s, j, r, d in product(
            range(7802, 7809), range(2, 18), range(3, 14), [1, 2, 4, 6]
        )
        if d < r
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("shortfall-fixed.json").write_text(json.dumps(out) + "\n")
