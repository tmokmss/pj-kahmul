import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run

base = encode(Path("delayrise.txt").read_text())


def shoot(c):
    launch, swap, fire, gap = c
    b = bytearray(base[: 2 * 9117])
    for i in range(9117, 9160):
        x = (
            1
            + 64 * (i >= launch and i != 9129)
            + 128 * ((i < swap and i % 2 == 0) or i in (fire, fire + gap))
        )
        b += bytes([x, (x & 192) + int(i == swap)])
    return bytes(b) + base[2 * 9160 :]


def test(c):
    b = shoot(c)
    r = next(rows(run(b[: 2 * 9190], False)))
    if r[11:14] != [10, 3, 0] or not re.search(r"\|322,864,184,\d+,2\b", r[-1]):
        return
    a = list(rows(run(b[: 2 * 9280]).split("@ 9120 ", 1)[1]))

    def first(x):
        return next(
            (r[2] for r in a if re.search(rf"\|322,{x},\d+,\d+,2\b", r[-1])), 9999
        )

    return [first(864), first(672), c, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (l, f - w, f, d)
        for l, f, w, d in product(
            range(9119, 9129), range(9130, 9154), [2, 4, 7, 12], range(4, 9)
        )
        if f - w >= 9117 and f + d < 9160
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2], sorted(out, key=lambda x: x[1])[:1])
    Path("mesaline-search.json").write_text(json.dumps(out) + "\n")
