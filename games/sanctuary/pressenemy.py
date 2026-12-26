import json
import os
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from orbitadapt import prefix, v
from orbitheal import early
from pressadapt import compare, heal
from run import encode, rows, run


def select(s):
    data = compare(s)
    if len(data) < 5:
        return [None, data]
    r = data[3]
    before = encode(prefix) + encode(data[-1])
    a = early(v[2 * 6597 :], r[7])
    b = heal(r[7])
    stop = next(i // 2 for i, (x, y) in enumerate(zip(a, b)) if x != y)
    z = bytearray(a[: 2 * stop])
    if r[11] != 1:
        z[81] |= 2 if r[11] == 12 else 1
    state = next(row for row in rows(run(before + z, seed=s)) if row[2] == r[2] + 463)
    bow = [x.strip() for x in state[-1].split("|") if x.startswith("311,1552,")]
    return [bow, data]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        data = list(pool.map(select, range(279001, 279065)))
    for i in (4, 5, None):
        outcomes = [
            r[i or (5 if any(x.endswith(",40") for x in bow) else 4)]
            for bow, r in data
            if bow is not None
        ]
        print(
            len(outcomes),
            Counter(x[0][2] for x in outcomes),
            sum(bool(x[0][4]) for x in outcomes),
            Counter(x[-1][1] for x in outcomes),
        )
    Path("pressenemy.json").write_text(json.dumps(data) + "\n")
