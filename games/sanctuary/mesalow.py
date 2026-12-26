import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from mesarelease import offset, release
from run import rows, run

src = release((9117, 4, 9136))


def shoot(q):
    boost, first, gap = q
    z = bytearray(src)
    for k in range(9162, 9217):
        j = 64 * (k < 9203 and k != boost - 1)
        f = 128 * (k in (first, first + gap))
        i = 2 * (k + offset)
        z[i : i + 2] = bytes((1 + j + f, j + f))
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    a = list(rows(run(shoot(q)[: 2 * (9252 + offset)]).split("@ 9200 ", 1)[1]))
    for r in a:
        m = re.search(r"\|322,672,200,(\d+),(\d+)", r[-1])
        if m and m[2] == "2":
            return [r[2], q, r[:15]]
    return [int(m[1]) + 9999, q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(product(range(9172, 9182), range(9178, 9196), range(4, 11)))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(r[0] < 9999 for r in out), out[:1])
    Path("mesalow-search.json").write_text(json.dumps(out) + "\n")
