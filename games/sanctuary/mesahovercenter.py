import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from mesahoverfastcheck import approach_press, fast, paths
from run import rows, run


def center(s):
    result, state = approach_press(s, paths)
    if state is None:
        return result[:3]
    start, u = state
    i = start[0]
    v = bytearray(u[: 2 * i] + fast[2 * 11190 :])
    stats = []
    for change in (False, True):
        if change and (start[3], start[5]) == (84979, -678):
            v[2 * (i + 1)] = (v[2 * (i + 1)] & 252) | 1
        a = list(rows(run(bytes(v), seed=s)))
        assert a[i] == start
        hit = next((p[:17] for p in a if p[1] == 82 and p[16] == 501), None)
        leave = next((p[:17] for p in a if p[1] == 85), None)
        stats.append([a[i + 20][:17], hit, leave, a[-1][:17]])
    return result[:3] + [start[:17], stats]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(center, range(343001, 343065)))
    subset = [t for t in out if len(t) == 5]
    print(len(out), len(subset))
    for i in range(2):
        print(
            {t[4][i][0][3] for t in subset},
            [sum(bool(t[4][i][j]) for t in subset) for j in (1, 2)],
        )
    Path("mesahovercenter.json").write_text(json.dumps(out) + "\n")
