import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from mesabrace import brace, route, rows, run, shoot
from mesacross import trial
from mesahold import hold


def outcome(z, s):
    a = list(rows(run(z, seed=s)))
    return [
        next((r[:15] for r in a if r[1] == 82 and r[3] < x * 512 and r[7] > 0), None)
        for x in (640, 448, 336)
    ] + [a[-1][:15]]


def test(s):
    d = trial(s)
    if len(d) == 3:
        return [s, None]
    z = route(d)
    a = list(rows(run(z, seed=s)))
    hit = next((r[2] for r in a if re.search(r"\|322,864,184,\d+,2\b", r[-1])), None)
    if hit is None:
        return [s, d[2]]
    state = next((r for r in a if r[2] == hit + 241 and r[1] == 82), None)
    if state is None or state[11] != 12:
        return [s, d[2], hit]
    k = state[0] + 6
    v = shoot(z, k, (2, 4))
    return [s, d[2], hit, state[:15]] + [
        outcome(u, s)
        for u in [v, hold(v, k + 263, (-2, 178, "f")), brace(v, k, (1, 185, 12, "."))]
    ]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        data = list(pool.map(test, range(305001, 305065)))
    ok = [r for r in data if len(r) == 7]
    print(
        len(ok),
        [[sum(r[i][j] is not None for r in ok) for j in range(3)] for i in [4, 5, 6]],
    )
    Path("mesaholdcheck.json").write_text(json.dumps(data) + "\n")
