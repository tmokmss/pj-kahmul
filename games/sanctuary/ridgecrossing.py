import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from mesacross import enter
from ridgecovercheck import best
from shaftrejoincheck import base
from shaftrock import crossing, fast, keyboard, rows, run


def compare(s):
    d, keys = crossing((s, 0, 11))
    r = d[2]
    if r[1] != 82:
        return d
    tail = enter(base, r)
    at = 2 * (7185 - 6589 + 4 * (r[8] < 14))
    assert tail[at : at + 120] == fast[2 * 7185 : 2 * 7245]
    new = tail[:at] + best[2 * 7185 : 2 * 7246] + tail[at + 120 :]
    for suffix in [tail, new]:
        z = keys + suffix[: 2 * 930]
        assert keyboard(z) == z
        a = list(rows(run(z, seed=s)))
        assert a[r[0]][:15] == r
        h = next(
            (v[2] - r[2] for v in a if re.search(r"\|322,1648,56,\d+,2\b", v[-1])), None
        )
        d.append(
            [h, a[r[0] + at // 2][:15] if len(a) > r[0] + at // 2 else None, a[-1][:15]]
        )
    return d


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    ref = compare(12345)
    assert [ref[i][0] for i in [3, 4]] == [219, 218]
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(compare, range(314001, 314065)))
    ok = [d for d in out if len(d) > 3]
    print(
        len(ok),
        [sum(d[i][0] is not None for d in ok) for i in [3, 4]],
        {(d[3][0], d[4][0]) for d in ok},
    )
    Path("ridgecrossing.json").write_text(json.dumps([ref, *out]) + "\n")
