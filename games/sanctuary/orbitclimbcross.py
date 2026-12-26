import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitclimbline import line
from orbitclimbmissile import missile
from run import rows, run

base = missile((15258, 0, 0, 5))


def test(q):
    v = line(base, q)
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
    jobs = [
        q
        for q in product(range(15210, 15311), [2, 4, 7, 12, 18], [0, 2], [0, 1])
        if q[0] + q[1] <= 15314
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == 0 for t in out), out[:1])
    Path("orbitclimbcross.json").write_text(json.dumps(out) + "\n")
