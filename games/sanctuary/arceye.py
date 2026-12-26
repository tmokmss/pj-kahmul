import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from arcsecond import fire, new
from run import rows, run


def eye(q):
    shot, t, i, j = q
    z = bytearray(new)
    z[2 * 15135 + 1] &= 252
    z[2 * 15147 + 1] &= 252
    z[2 * i + 1] |= 1
    z[2 * j + 1] |= 2
    return fire(shot)[: 2 * t] + z[29774:]


def test(q):
    w = eye(q)
    r = next(rows(run(w[: 2 * (q[1] + 434)], False)))
    if r[16] < 400:
        return
    return [q, r[:17], next(rows(run(w + bytes(80), False)))[:17]]


if __name__ == "__main__":
    assert eye(((14810, 4, 59), 14887, 15135, 15147)) == new
    cases = [((14804, 8, 66), 14885), ((14810, 4, 66), 14885), ((14809, 5, 63), 14886)]
    jobs = [
        (*c, i, j)
        for c, i, j in product(cases, range(15127, 15146), range(15136, 15154))
        if i < j
    ]
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[-1][1] == 91 for t in out), out[:1])
    Path("arceye.json").write_text(json.dumps(out) + "\n")
