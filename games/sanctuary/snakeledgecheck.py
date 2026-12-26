import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from snakeflankcheck import cross, measure, rows, run
from snakeledgehold import entry, hold


def test(s):
    _, v = cross(s)
    if v is None:
        return [s]
    r = next(rows(run(v, False, seed=s)))
    if r[1] != 82 or not r[7] or not r[10] & 8 or r[11] != 1 or r[12] < 2:
        return [s, r[:15]]
    q = (0, 1, 20, 0) if r[3] <= 1886 * 512 else (10, 12, 24, 0)
    continuation = hold(q)[len(entry) :]
    return [
        s,
        r[:15],
        measure(v + continuation, s),
        measure(v + hold((0, 1, 20, 0))[len(entry) :], s),
    ]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(test, range(347001, 347065)))
    print(
        len(out),
        sum(len(t) == 4 for t in out),
        [sum(len(t) == 4 and bool(t[i][1]) for t in out) for i in (2, 3)],
    )
    Path("snakeledgecheck.json").write_text(json.dumps(out) + "\n")
