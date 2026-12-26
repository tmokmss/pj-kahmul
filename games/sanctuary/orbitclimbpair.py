import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitclimbshot import sources
from run import rows, run


def pair(q):
    n, a, b, d, e, stop = q
    v = bytearray(sources[n])
    for j in range(15122, 15161):
        k = 2 * (j - n)
        v[k + 1] &= 252
        if a - 1 <= j <= b + 1:
            f = {a: d, b: e}.get(j, 0)
            v[k] = (v[k] & 115) | f
            v[k + 1] = (v[k + 1] & 127) | (f & 128)
    v[2 * (a - n) - 1] |= 1
    v[2 * (b + stop - n) + 1] |= 2
    return bytes(v)


def test(q):
    v = pair(q)
    r = next(rows(run(v[: 2 * (15319 - q[0])], False)))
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
            [4, 6],
            range(15131, 15146),
            range(15146, 15158),
            [128, 132],
            [128, 132],
            [0, 2],
        )
        if q[2] - q[1] >= 4
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == 0 for t in out), out[:1])
    Path("orbitclimbpair.json").write_text(json.dumps(out) + "\n")
