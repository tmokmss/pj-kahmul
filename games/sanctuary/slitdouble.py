import os
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import rows, run
from select_run import compact
from slitpair import pair


def double(c):
    t, gap, h = c
    b = pair((5060, h, t, 0, 2, 5111))
    for i in range(t, 5165):
        b[2 * i] &= 127
        if i in (t, t + gap):
            b[2 * i] |= 128
    return b


def test(c):
    r = next(rows(run(double(c)[:10248], False)))
    m = re.search(r"\|322,672,200,(\d+),(\d+)", r[-1])
    if m and r[7] == 49 and r[12] == 3:
        return -int(m[2]), int(m[1]), -r[14], c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = list(product(range(5063, 5087), range(4, 17), [26, 28, 30, 33, 40, 50]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), Counter(z[0] for z in out), out[:2])
    Path(".local/slitdouble").write_text(repr(out))
    if out:
        Path("slitdouble.txt").write_text(compact(double(out[0][-1])[:10248]))
