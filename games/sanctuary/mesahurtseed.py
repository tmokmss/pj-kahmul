import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from mesahurteye import base
from mesahurtrush import best
from ridgebrace import crossing
from run import rows, run


def measure(v, s):
    a = list(rows(run(v, seed=s)))
    ticks = [
        next(
            (
                r[2]
                for r in a
                if r[1] == 82 and re.search(rf"\|322,{x},\d+,\d+,2\b", r[-1])
            ),
            None,
        )
        for x in (864, 672)
    ]
    passed = next(
        (r[:15] for r in a if r[1] == 82 and r[3] <= 640 * 512 and r[7]), None
    )
    return [*ticks, passed, a[-1][:17]]


def trial(s):
    d, k = crossing((s, 0, 11))
    if d[2][1] != 82:
        return [s, d[2]]
    return [s, d[2], *[measure(k + v[2 * 6805 :], s) for v in (best, base)]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    for v in (best, base):
        assert next(r[0] for r in rows(run(v)) if r[1] == 82) == 6805
    fixed = [[measure(v, 12345) for v in (best, base)] for _ in range(3)]
    assert fixed[0] == fixed[1] == fixed[2]
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(trial, range(340001, 340065)))
    print(fixed[0])
    print(
        len(out),
        sum(len(t) == 4 for t in out),
        [
            [sum(len(t) == 4 and bool(t[i][j]) for t in out) for j in range(3)]
            for i in (2, 3)
        ],
    )
    Path("mesahurtseed.json").write_text(
        json.dumps({"fixed": fixed, "other": out}) + "\n"
    )
