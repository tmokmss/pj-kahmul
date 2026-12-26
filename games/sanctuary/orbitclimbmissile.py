import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitclimbbelow import below
from run import rows, run

base = below((15151, 15165, 4, 0))


def missile(q):
    start, n, d, lead = q
    v = bytearray(base)
    for k in (15246, 15249):
        v[2 * k + 1] &= 252
    v[2 * (start - lead) + 1] |= 1
    v[2 * (start + n) + 1] |= 2
    v[2 * start - 2] &= 127
    v[2 * start - 1] &= 127
    v[2 * start] = (v[2 * start] & 115) | 128 | d
    v[2 * start + 1] |= 128
    return bytes(v)


def test(q):
    v = missile(q)
    r = next(rows(run(v[:30628], False)))
    if not r[7] or r[4] > 51200:
        return
    hp = [
        max(0, int(s.split(",")[3]) - 899)
        for s in r[-1].split("|")
        if s.startswith("342,")
    ]
    if len(hp) == 8:
        return [sum(hp), q, hp, r[:17]]


if __name__ == "__main__":
    jobs = list(product(range(15234, 15304), [0, 2, 4], [0, 8], [1, 3, 5]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == 0 for t in out), out[:1])
    Path("orbitclimbmissile.json").write_text(json.dumps(out) + "\n")
