import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitclimbrear import base
from run import rows, run


def burst(q):
    i, j, left, d, e = q
    v = bytearray(base)
    v[2 * 15135 + 1] &= 252
    for k in range(15131, j + 2):
        f = {i: d, j: e}.get(k, 0)
        v[2 * k] = (v[2 * k] & 112) | f | (1 if k < left or k >= 15148 else 2)
        v[2 * k + 1] = (v[2 * k + 1] & 127) | (f & 128)
    v[2 * j + 1] |= 2
    return bytes(v)


def test(q):
    v = burst(q)
    r = next(rows(run(v[:30630], False)))
    if not r[7] or r[4] > 51200:
        return
    hp = [
        max(0, int(s.split(",")[3]) - 899)
        for s in r[-1].split("|")
        if s.startswith("342,")
    ]
    if len(hp) == 8:
        return [sum(hp[5:]), sum(hp), q, hp, r[:17]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(
            range(15132, 15140),
            range(15136, 15151),
            range(15133, 15144, 2),
            [128, 132],
            [128, 132],
        )
        if q[1] - q[0] >= 4 and q[2] <= q[1] + 2
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == 0 for t in out), out[:1])
    Path("orbitclimbburst.json").write_text(json.dumps(out) + "\n")
