import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from driftcarry import trial as carry
from flarewing import data, trial
from orbitjetcheck import best as previous
from run import encode, rows, run

v = encode(Path("crownstreamburst.txt").read_text())


def compare(s, old=previous, target=v):
    fixed = [next(rows(run(w, False, seed=s)))[:17] for w in (old, target)]
    r = carry(s)
    entry, _, press = r[4]
    out = [s, fixed, entry, press]
    if not press:
        return out
    _, keys, a = trial(r, data["search"][0])
    out.append(a[-1][:17])
    start = next((t for t in a if t[1] == 87 and "340,448,298,1000,11" in t[-1]), None)
    if not start:
        return out
    aligned = []
    for w in (old, target):
        z = keys[: 2 * start[0]] + w[2 * 14092 :]
        b = list(rows(run(z, seed=s)))
        assert b[start[0]] == start
        hit = next(
            (t[:19] for t in b if t[1] == 87 and t[24] and t[16] in (221, 222)), None
        )
        aligned.append([hit, b[-1][:19]])
    return out + [start[:19], aligned]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert (
        next(
            t[0] for t in rows(run(v)) if t[1] == 87 and "340,448,298,1000,11" in t[-1]
        )
        == 14092
    )
    with ThreadPoolExecutor(4) as p:
        a = list(p.map(compare, range(337001, 337065)))
    print(
        sum(r[2][1] == 82 for r in a),
        sum(bool(r[3]) for r in a),
        sum(len(r) == 7 for r in a),
        [sum(len(r) == 7 and r[6][i][0] != None for r in a) for i in range(2)],
    )
    Path("crownstreamseed.json").write_text(json.dumps(a) + "\n")
