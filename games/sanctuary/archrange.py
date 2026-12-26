import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from archverify import best
from keymap import keyboard
from run import rows, run


def fire(q):
    swap, i, j = q
    z = bytearray(best)
    for k in range(9178, 9211):
        shot = (swap and k % 2 and 9179 <= k < swap) or k in (i, j)
        z[2 * k] = (z[2 * k] & 127) | 128 * bool(shot)
        z[2 * k + 1] = (
            (z[2 * k + 1] & 124)
            | 128 * bool(shot)
            | 2 * (swap and k == 9178)
            | (k == swap)
        )
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = fire(q)
    a = list(rows(run(z[:18510]).split("@ 9200 ", 1)[1]))
    t = next((r for r in a if re.search(r"\|322,672,200,\d+,2\b", r[-1])), None)
    if t and t[2] < 2670:
        return [t[2], q, next(r[:15] for r in a if r[0] == 9244)]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert fire((9194, 9200, 9210)) == best
    jobs = [
        (s, i, j)
        for s, i, j in product(
            [0, 9180, 9184, 9188, 9192, 9194], range(9178, 9202), range(9182, 9211)
        )
        if s < i and 4 <= j - i <= 14
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("archrange-search.json").write_text(json.dumps(out) + "\n")
