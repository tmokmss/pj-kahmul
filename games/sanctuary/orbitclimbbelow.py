import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitclimbjump import jump
from run import rows, run

base = jump((15264, 7, 15266, 1))


def below(q):
    a, b, d, phase = q
    v = bytearray(base)
    for i in range(a, b):
        f = 128 * (i % 2 == phase)
        v[2 * i] = (v[2 * i] & 115) | d | f
        v[2 * i + 1] = (v[2 * i + 1] & 127) | f
    return bytes(v)


def test(q):
    v = below(q)
    r = next(rows(run(v[:30634], False)))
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
    jobs = [
        q
        for q in product(range(15145, 15168), range(15148, 15176), [4, 8], [0, 1])
        if q[0] < q[1]
        and not q[0] <= 15157 < q[1]
        or q[0] <= 15157 < q[1]
        and q[2] == 4
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == 0 for t in out), out[:1])
    Path("orbitclimbbelow.json").write_text(json.dumps(out) + "\n")
