import os
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from arcgate import arc
from run import rows, run
from select_run import compact


def lane(c):
    j, h, t, k, g = c
    b = arc((j, h, t))
    b[2 * k] &= 191
    b[2 * (t + g)] |= 128
    return b


def hp(r):
    return int(re.search(r"\|322,368,184,(\d+),", r[-1])[1])


def test(c):
    b = lane(c)
    r = next(rows(run(b, False)))
    if hp(r) < 1000:
        e = next(rows(run(b[: 2 * (c[2] + c[4] + 1)], False)))
        return hp(r), -e[3] // 512, e[14], r[3] // 512, -r[7], c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    a = arc((5389, 16, 5416))
    Path("arcgate.txt").write_text(compact(a))
    for i in range(2):
        r = list(rows(run(a)))
        print(
            r[5417][3:5],
            r[5417][14],
            min(x[3] for x in r[5417:]),
            hp(r[-1]),
            flush=True,
        )
        a[10832] &= 127
    cases = list(
        product(
            range(5386, 5393),
            range(13, 19),
            range(5414, 5420),
            range(5414, 5419),
            [4, 6, 8],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(cases),
        len(out),
        Counter(z[0] for z in out),
        out[:1],
        min((z for z in out if z[1] <= -673), default=None),
    )
    Path(".local/arclane").write_text(repr(out))
    if out:
        Path("arclane.txt").write_text(compact(lane(out[0][-1])))
