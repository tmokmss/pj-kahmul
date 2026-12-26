import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from shaftrock import crossing
from snakeflank import arm, flank, prefix

best = flank((1, 2, 43, 1))


def measure(v, s=12345):
    assert keyboard(v) == v
    a = list(rows(run(v, seed=s)))
    start = next((r[:15] for r in a if r[1] == 82), None)
    hit = next((r[:15] for r in a if re.search(r"\|322,1792,136,\d+,2\b", r[-1])), None)
    return [start, hit, a[-1][:15]]


def cross(s):
    d, k = crossing((s, 0, 11))
    if d[2][1] != 82:
        return d[2], None
    v = bytearray(prefix[:4472] + k[4472:])
    for i in range(2236, len(v) // 2):
        v[2 * i + 1] &= 252
    v[2 * 2300 + 1] |= 1
    z = bytearray(best[2 * 6805 :])
    n = 4 * (d[2][8] < 14)
    z[68:68] = encode("l") * n
    z[2 * (36 + n) + 1] |= 2
    return d[2], bytes(v + z)


def test(s):
    fixed = next(rows(run(best, False, seed=s)))[:15]
    r, v = cross(s)
    return [s, fixed, r] if v is None else [s, fixed, r, measure(v, s)]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    controls = []
    for v in [arm((0, 0, 0, 0, 0)), arm((1, 1, 1, 1, 1)), prefix]:
        controls.append(measure(v[: 2 * 7404] + best[2 * 7404 :]))
    for i in range(7447, 7486, 2):
        controls.append(
            measure(
                best[: 2 * i]
                + bytes((best[2 * i] & 127, best[2 * i + 1] & 127))
                + best[2 * i + 2 :]
            )
        )
    print([(t[0][12], t[1] and t[1][2]) for t in controls], flush=True)
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(test, range(346001, 346065)))
    a = [t[-1] for t in out if len(t) == 4 and t[-1][0]]
    print(len(out), len(a), sum(t[1] is not None for t in a), {t[1][1] for t in out})
    Path("snakeflankcheck.json").write_text(
        json.dumps({"controls": controls, "seeds": out}) + "\n"
    )
