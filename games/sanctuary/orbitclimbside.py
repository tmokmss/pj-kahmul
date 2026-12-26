import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitclimbburst import burst
from run import rows, run

base = burst((15132, 15136, 15137, 128, 128))


def side(q):
    a, b, d, phase = q
    v = bytearray(base)
    for i in range(a, b):
        f = 128 * (i % 2 == phase)
        v[2 * i] = 1 | d | f
        v[2 * i + 1] = f
    return bytes(v)


def test(q):
    v = side(q)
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
        for q in product(range(15137, 15155), range(15138, 15158), [0, 4, 8], [0, 1])
        if q[1] > q[0]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == 0 for t in out), out[:1])
    Path("orbitclimbside.json").write_text(json.dumps(out) + "\n")
