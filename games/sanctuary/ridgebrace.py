import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from mesaholdcheck import brace, outcome, shoot
from ridgeempty import adapt, crossing, rows, run


def test(s):
    d, keys = crossing((s, 0, 11))
    if d[2][1] != 82:
        return d
    z = keys + adapt(d[2], (36, 1, 1, 8))
    a = list(rows(run(z, seed=s)))
    hit = next((r[2] for r in a if re.search(r"\|322,864,184,\d+,2\b", r[-1])), None)
    if hit is None:
        return d + [None]
    state = next((r for r in a if r[2] == hit + 241 and r[1] == 82), None)
    if state is None or state[11] != 12:
        return d + [hit]
    k = state[0] + 6
    v = shoot(z, k, (2, 4))
    w = brace(v, k, (1, 185, 12, "."))
    return d + [hit, state[:15], outcome(z, s), outcome(v, s), outcome(w, s)]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        data = list(pool.map(test, range(316001, 316065)))
    ok = [r for r in data if len(r) == 8]
    print(
        sum(r[2][1] == 82 for r in data),
        len(ok),
        [[sum(r[i][j] is not None for r in ok) for j in range(3)] for i in [5, 6, 7]],
    )
    Path("ridgebrace.json").write_text(json.dumps(data) + "\n")
