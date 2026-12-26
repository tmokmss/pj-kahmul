import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from keymap import keyboard
from mesafinal import record
from mesavalidate import best, new
from ridgeadapt import prefix, trial
from run import encode, rows, run


def enter(z, r):
    hp = r[7]
    v = bytearray(z[2 * 6592 :])
    if hp < 40:
        k = next(
            i
            for limit, i in [(10, 7521), (22, 7721), (27, 8076), (39, 8236)]
            if hp <= limit
        )
        start = 2 * (k + 1 - 6592)
        v[start - 2] |= 32
        v[start - 1] |= 16
        v[start : 2 * (8801 - 6592)] = (
            z[2 * 8585 : 2 * 8801] + z[2 * (k + 1) : 2 * 8584] + encode("l")
        )
    if r[8] < 14:
        v[68:68] = encode("l4")
    if r[11] != 1:
        v[2 * (40 if r[8] < 14 else 36) + 1] |= 2 if r[11] == 12 else 1
    return bytes(v)


def compare(seed):
    d = trial(seed)
    if len(d) == 3:
        return d
    b = encode(prefix) + encode(d[-1])
    result = []
    for z in (new, best, record):
        keys = b + enter(z, d[2])
        assert keyboard(keys) == keys
        a = list(rows(run(keys, seed=seed)))
        hits = [
            next(
                (
                    r[2] - d[2][2]
                    for r in a
                    if re.search(rf"\|322,{x},{y},\d+,2\b", r[-1])
                ),
                None,
            )
            for x, y in [(1584, 200), (864, 184), (672, 200), (368, 184), (336, 184)]
        ]
        result.append([hits, a[-1][:15]])
    return d[:3] + result + [d[-1]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    entry = next(rows(run(best[:13184], False)))
    assert best[:13184] + enter(best, entry) == best
    with ThreadPoolExecutor(3) as pool:
        out = list(pool.map(compare, range(301001, 301065)))
    ok = [d for d in out if len(d) > 3]
    print(
        len(ok),
        [
            [sum(d[i][0][j] is not None for d in ok) for j in range(5)]
            for i in (3, 4, 5)
        ],
    )
    Path("mesacross.json").write_text(json.dumps(out) + "\n")
