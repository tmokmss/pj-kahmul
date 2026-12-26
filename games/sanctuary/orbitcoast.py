import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitopening import bases, best
from run import rows, run


def coast(q):
    route, stop, left, swap = q
    z = bytearray(bases[route] + bytes(100))
    for i in range(15913, 15934):
        j = 2 * (i + 4 * route)
        z[j] = (z[j] & 252) | (2 if i < stop else 1 if i >= left else 0)
    for i in range(15950, 15961):
        j = 2 * (i + 4 * route) + 1
        z[j] = (z[j] & 252) | (i == swap)
    return bytes(z)


def test(q):
    v = coast(q)
    r = next(rows(run(v, False)))
    if r[1] == 91:
        return [r[2], q, r[:17]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(
            [0, 1], range(15913, 15924), range(15913, 15933), range(15954, 15960)
        )
        if q[1] <= q[2]
    ]
    assert coast((0, 15916, 15919, 15957)) == best + bytes(100)
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(
        len(jobs),
        len(out),
        [next((t for t in out if t[1][0] == r), None) for r in range(2)],
    )
    Path("orbitcoast.json").write_text(json.dumps(out) + "\n")
