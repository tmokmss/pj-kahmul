import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitclimbshot import shoot
from run import rows, run

base = shoot((4, 15132, 15139, 128, 128))


def rear(q):
    i, n, d, phase = q
    v = bytearray(base)
    for j in range(i, i + n):
        f = 128 * (j % 2 == phase)
        v[2 * j] = (v[2 * j] & 115) | f | d
        v[2 * j + 1] = (v[2 * j + 1] & 127) | f
    return bytes(v)


def test(q):
    v = rear(q)
    r = next(rows(run(v[:30630], False)))
    if not r[7]:
        return
    hp = [
        max(0, int(s.split(",")[3]) - 899)
        for s in r[-1].split("|")
        if s.startswith("342,")
    ]
    return [sum(hp), q, hp, r[:17]]


if __name__ == "__main__":
    jobs = list(product(range(15175, 15211), range(2, 21, 2), [4, 8], [0, 1]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[2][5] == 0 for t in out), out[:1])
    Path("orbitclimbrear.json").write_text(json.dumps(out) + "\n")
