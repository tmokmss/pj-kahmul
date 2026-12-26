import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from ridgeempty import adapt, base, crossing, enter, keyboard, rows, run


def compare(s):
    d, keys = crossing((s, 0, 11))
    r = d[2]
    if r[1] != 82:
        return d
    old = adapt(r, (36, 1, 1, 8))
    if r[8] < 14:
        old = old[:68] + enter(base, r)[68:92] + old[92:]
    for suffix in [old, adapt(r, (36, 1, 1, 8))]:
        z = keys + suffix
        assert keyboard(z) == z
        a = list(rows(run(z, seed=s)))
        assert a[r[0]][:15] == r
        hits = [
            next(
                (v[2] - r[2] for v in a if re.search(rf"\|322,{x},{y},\d+,2\b", v[-1])),
                None,
            )
            for x, y in [
                (1648, 56),
                (1792, 136),
                (1584, 200),
                (864, 184),
                (672, 200),
                (368, 184),
            ]
        ]
        d.append([hits, a[-1][:15]])
    return d


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        data = list(pool.map(compare, range(315001, 315065)))
    ok = [r for r in data if len(r) > 3]
    for group in (ok, [r for r in ok if r[2][8] < 14]):
        print(
            len(group),
            [
                [sum(r[i][0][j] is not None for r in group) for j in range(6)]
                for i in (3, 4)
            ],
        )
    Path("ridgeemptycheck.json").write_text(json.dumps(data) + "\n")
