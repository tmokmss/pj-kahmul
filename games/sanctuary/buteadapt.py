import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from butelink import sync, winner, z
from keymap import keyboard
from orbitadapt import prefix, trial
from pressadapt import heal
from run import encode, rows, run

new = sync(z)


def compare(s):
    entry = trial((s, 12))
    if len(entry) < 5:
        return entry
    r = entry[3]
    begin = encode(prefix) + encode(entry[-1])
    v = bytearray(heal(r[7])[: 2 * (9120 - 6597)])
    if r[11] != 1:
        v[81] |= 2 if r[11] == 12 else 1
    out = []
    for route in (winner, new):
        b = begin + v + route[18240:]
        assert b == keyboard(b)
        a = list(rows(run(b, seed=s)))
        gates = [
            next(
                (t[2] - r[2] for t in a if re.search(rf"\|322,{x},{y},\d+,2\b", t[-1])),
                None,
            )
            for x, y in [(864, 184), (672, 200), (368, 184), (336, 184)]
        ]
        out.append([gates, a[-1][:16]])
    return entry[:4] + out + [entry[-1]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert heal(40)[: 2 * (9120 - 6597)] == new[13194:18240] == winner[13194:18240]
    with ThreadPoolExecutor(2) as pool:
        data = list(pool.map(compare, range(285001, 285033)))
    ok = [r for r in data if len(r) > 4]
    for i in (4, 5):
        print(
            len(ok),
            [sum(bool(x[i][0][j]) for x in ok) for j in range(4)],
            {x[i][1][1] for x in ok},
        )
    Path("buteadapt.json").write_text(json.dumps(data) + "\n")
