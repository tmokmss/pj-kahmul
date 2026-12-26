import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from keymap import keyboard
from ridgeempty import adapt, crossing
from run import rows, run
from salvoarc import base
from salvocontrol import new


def hits(a):
    return [
        next((r[2] for r in a if re.search(rf"\|322,{x},{y},\d+,2\b", r[-1])), None)
        for x, y in [(1584, 200), (864, 184), (672, 200)]
    ]


def enter_slope(s):
    d, k = crossing((s, 0, 11))
    p = d[2]
    if p[1] != 82:
        return [s, p], None
    v = k + adapt(p, (36, 1, 1, 8))
    i = v.index(base[2 * 8197 : 2 * 8242]) // 2
    a = list(rows(run(v, seed=s)))
    if len(a) <= i:
        return [s, p, None], None
    r = a[i]
    out = [s, p, r[:15], hits(a)]
    if r[3:7] != [813176, 52364, -1535, 1535] or r[11] != 1:
        return out, None
    return out, (v, i, a[-1][:15])


def compare(s):
    out, entry = enter_slope(s)
    if not entry:
        return out
    v, i, last = entry
    w = v[: 2 * i] + new[2 * 8197 : 2 * 8494] + v[2 * (i + 298) :]
    assert keyboard(w) == w
    b = list(rows(run(w, seed=s)))
    return [*out, hits(b), last, b[-1][:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(compare, range(333001, 333065)))
    same = [r for r in out if len(r) == 7]
    print(
        sum(r[1][1] == 82 for r in out),
        len(same),
        [[sum(bool(r[i][j]) for r in same) for j in range(3)] for i in (3, 4)],
        sum(r[3][0] and r[4][0] and r[3][0] - r[4][0] == 1 or 0 for r in same),
    )
    Path("salvoapply.json").write_text(json.dumps(out) + "\n")
