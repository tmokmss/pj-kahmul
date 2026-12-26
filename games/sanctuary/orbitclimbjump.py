import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitclimbline import base, line
from run import rows, run


def jump(q):
    start, n, shoot, phase = q
    z = bytearray(line(line(base, (15225, 4, 0, 0)), (15306, 8, 0, 1)))
    for i in range(15259, 15281):
        for j in (2 * i, 2 * i + 1):
            z[j] = (z[j] & 191) | 64 * (start <= i < start + n)
    return line(z, (shoot, 12, 0, phase))


def test(q):
    v = jump(q)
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
    jobs = list(
        product(range(15260, 15274), range(3, 12), range(15257, 15278, 3), [0, 1])
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == 0 for t in out), out[:1])
    Path("orbitclimbjump.json").write_text(json.dumps(out) + "\n")
