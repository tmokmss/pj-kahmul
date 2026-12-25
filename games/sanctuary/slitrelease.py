import os
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import rows, run
from select_run import compact
from slitpair import pair


def release(c):
    t, h, w, d = c
    b = pair((t, h, w, 0, d, 5111))
    b[2 * 5054] &= 127
    for i in range(5105, 5165):
        b[2 * i] &= 127
    return b


def test(c):
    r = next(rows(run(release(c)[:10248], False)))
    m = re.search(r"\|322,672,200,(\d+),(\d+)", r[-1])
    if m and r[7] == 49 and r[12] == 3:
        return -int(m[2]), int(m[1]), -r[14], c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = list(
        product(range(5057, 5064), [25, 28, 31, 36, 46], range(5062, 5087), [2, 3])
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), Counter((z[0], z[2]) for z in out), out[:2])
    Path(".local/slitrelease").write_text(repr(out))
    if out:
        Path("slitrelease.txt").write_text(compact(release(out[0][-1])[:10248]))
