import os
import random
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run import encode, rows, run
from select_run import compact

prefix = encode(Path("slitdrop.txt").read_text())


def pair(c):
    t, h, w, p, d, j = c
    b = bytearray(prefix + encode("l110"))
    for i in range(5055, 5165):
        b[2 * i + 1] = 2 if i == 5055 else int(i == w)
        if t <= i < t + h or j <= i < j + 14:
            b[2 * i] |= 64
        if (i < w and i % 2 == 0) or (i >= w + p and (i - w - p) % d == 0):
            b[2 * i] |= 128
    return b


def test(c):
    r = next(rows(run(pair(c)[:10248], False)))
    m = re.search(r"\|322,672,200,(\d+),(\d+)", r[-1])
    if m:
        return -int(m[2]), int(m[1]), -r[7], -r[14], r[12], c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    g = random.Random(9133)
    cases = [
        (
            g.randint(5056, 5078),
            g.randint(18, 50),
            g.randint(5076, 5101),
            g.randint(0, 7),
            g.randint(2, 5),
            g.randint(5090, 5115),
        )
        for _ in range(2300)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(cases),
        len(out),
        Counter((z[0], z[2], z[4]) for z in out).most_common(8),
        out[:1],
    )
    Path(".local/slitpair").write_text(repr(out))
    if out:
        Path("slitpair.txt").write_text(compact(pair(out[0][-1])[:10248]))
