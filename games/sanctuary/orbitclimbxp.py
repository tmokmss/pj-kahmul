import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitclimbrear import base
from run import rows, run


def swap(q):
    start, stop, d, skip = q
    v = bytearray(base)
    v[2 * start + 1] |= d
    v[2 * stop + 1] |= 3 - d
    if skip:
        for i in range(start + 1, stop + 1):
            v[2 * i] &= 127
            v[2 * i + 1] &= 127
    return bytes(v)


def test(q):
    z = swap(q)
    r = next(rows(run(z[:30630], False)))
    if not r[7]:
        return
    hp = [
        max(0, int(s.split(",")[3]) - 899)
        for s in r[-1].split("|")
        if s.startswith("342,")
    ]
    return [sum(hp), q, hp, r[:17]]


if __name__ == "__main__":
    jobs = list(
        product(range(15154, 15167), range(15167, 15188), [1, 2], [False, True])
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("orbitclimbxp.json").write_text(json.dumps(out) + "\n")
