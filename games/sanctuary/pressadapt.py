import json
import os
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from keymap import keyboard
from orbitadapt import prefix, trial, v
from orbitheal import early
from run import encode, rows, run

winner = encode(Path("pressapproach.txt").read_text())


def heal(hp):
    i = next(
        i
        for h, i in [(10, 7530), (22, 7730), (27, 8086), (39, 8247), (50, 8595)]
        if hp <= h
    )
    if i == 8595:
        return winner[2 * 6597 :]
    z = bytearray(winner[2 * 6597 : 2 * (i + 1)])
    z[-2] |= 32
    z[-1] |= 16
    z += (
        winner[2 * 8596 : 2 * 8812]
        + winner[2 * (i + 1) : 2 * 8595]
        + encode("l")
        + winner[2 * 8812 :]
    )
    return bytes(z)


def observe(z, s, r):
    assert keyboard(z) == z
    a = list(rows(run(z, seed=s)))
    gates = [
        next(
            (p[2] - r[2] for p in a if re.search(rf"\|322,{x},\d+,\d+,2\b", p[-1])),
            None,
        )
        for x in [1648, 1792, 1584, 864, 672]
    ]
    xp = next((p[11:15] for p in a if p[2] == r[2] + 1030), None)
    heal = next(
        (p[2] - r[2] for p in a if p[1] == 82 and p[7] == 50 and p[2] > r[2]), None
    )
    return [gates, xp, heal, a[-1][:15]]


def compare(s):
    result = trial((s, 12))
    if len(result) < 5:
        return result
    _, _, _, r, _, _, k = result
    b = encode(prefix) + encode(k)
    data = []
    for tail in [early(v[2 * 6597 :], r[7]), heal(r[7])]:
        z = bytearray(tail)
        if r[11] != 1:
            z[2 * 40 + 1] |= 2 if r[11] == 12 else 1
        data.append(observe(b + z, s, r))
    return result[:4] + data + [k]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        data = list(pool.map(compare, range(277001, 277033)))
    ok = [r for r in data if len(r) > 4]
    for i in (4, 5):
        print(
            len(ok),
            [sum(bool(x[i][0][j]) for x in ok) for j in range(5)],
            Counter(x[i][0][2] for x in ok),
            Counter(x[i][-1][1] for x in ok),
        )
    Path("pressadapt.json").write_text(json.dumps(data) + "\n")
