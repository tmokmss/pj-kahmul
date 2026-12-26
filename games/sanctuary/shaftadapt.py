import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from adaptive import cross, live, unpack
from mesacross import enter
from select_run import compact
from shaftrejoincheck import base
from shaftwait import encode, fast, keyboard, rows, run, wait

ref = list(rows(run(fast[:13178])))
moves = unpack(fast)


def trial(s):
    early = list(rows(run(fast[:1552] + encode(".28"), seed=s)))
    n = next((r[0] - 776 for r in early[776:] if r[13] >= 15), 28)
    result = []
    for delay in sorted({0, n}):
        start = None

        def choose(r, actions, delay=delay):
            nonlocal start
            if r[1] != 81:
                return
            i = r[0] - delay
            if (
                start is None
                and r[-1].startswith("Ended")
                and r[21] == 292
                and (
                    i >= 6589
                    or r[7] < 30
                    or max(abs(r[k] - ref[i][k]) for k in (3, 4)) > 6144
                )
            ):
                start = i
            if start is None:
                return moves[i] if i < 6589 else None
            return unpack(keyboard(encode(cross(r, actions))))[0]

        v = wait((".", delay, 4))
        keys, end = live(compact(v[: 2 * (2236 + delay)]), choose, 5300, s)
        z = encode(keys)
        if end[1] == 82:
            z += enter(base, end)
        assert keyboard(z) == z
        a = list(rows(run(z, seed=s)))
        assert a[end[0]][:15] == end[:15]
        assert a[776 + delay][:15] == early[776 + delay][:15]
        hits = [
            next((r[2] for r in a if re.search(rf"\|322,{x},{y},\d+,2\b", r[-1])), None)
            for x, y in [(1584, 200), (864, 184), (672, 200), (368, 184)]
        ]
        result.append([delay, a[826 + delay][:15], end[:15], hits, a[-1][:15], start])
    return [s, result[0], result[-1], next(rows(run(fast, False, seed=s)))[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    print(trial(12345)[1][:5], flush=True)
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(trial, range(311001, 311065)))
    for i in (1, 2):
        print(
            sum(d[i][0] for d in out),
            sum(d[i][1][12:14] == [2, 1] for d in out),
            sum(d[i][2][1] == 82 for d in out),
            [sum(d[i][3][j] is not None for d in out) for j in range(4)],
        )
    Path("shaftadapt.json").write_text(json.dumps(out) + "\n")
