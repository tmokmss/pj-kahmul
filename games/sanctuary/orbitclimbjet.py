import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitclimbcross import base, line
from orbitjetcheck import best
from run import rows, run


def jet(q):
    a, n, b, flip = q
    v = bytearray(line(base, (15294, 2, 0, 0)))
    for i in range(15288, 15304):
        for k in (2 * i, 2 * i + 1):
            v[k] = (v[k] & 191) | 64 * (a <= i < a + n or i >= b)
        if i == a:
            v[2 * i] = (v[2 * i] & 243) | 4
        if i == b:
            v[2 * i] = (v[2 * i] & 240) | 2
    if flip:
        v[2 * flip] ^= 3
    return bytes(v)


def test(q):
    v = jet(q)
    r = next(rows(run(v[:30636], False)))
    if not r[7] or r[4] > 51200:
        return
    hp = [
        max(0, int(s.split(",")[3]) - 899)
        for s in r[-1].split("|")
        if s.startswith("342,")
    ]
    if len(hp) != 8:
        return
    e = []
    if r[16] >= 400:
        a = next(t for t in rows(run(v[:30636])) if t[0] > 15300 and t[16] == 400)
        e = next(rows(run(v[: 2 * a[0]] + best[30638:] + bytes(80), False)))[:17]
        r = a
    return [-r[16], sum(hp), q, hp, r[:17], e]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(
            range(15288, 15296),
            range(1, 6),
            range(15295, 15304),
            [0, 15290, 15293, 15296, 15300, 15305],
        )
        if q[0] + q[1] < q[2]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(bool(t[-1]) for t in out), out[:1])
    Path("orbitclimbjet.json").write_text(json.dumps(out) + "\n")
