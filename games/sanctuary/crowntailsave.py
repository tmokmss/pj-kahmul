import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crowntailxp import swap
from run import rows, run

pts = {}
for t in json.loads(Path("crowntailxp.json").read_text()):
    if t[-1] and t[-1][1] == 91:
        pts.setdefault(t[-1][2], t[2])


def save(q):
    p, i, j, k = q
    v = bytearray(swap(pts[p]))
    for h in (15138, 15243, 15246):
        v[2 * h + 1] &= 252
    for h, d in [(i, 2), (j, 1), (k, 2)]:
        v[2 * h + 1] |= d
    return bytes(v)


def test(q):
    v = save(q)
    r = next(rows(run(v[:30622], False)))
    if r[16] < 400:
        return
    e = next(rows(run(v, False)))
    return [e[1] != 91, e[2], q, e[:17]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(
            pts, range(15133, 15140), range(15236, 15247), range(15241, 15250)
        )
        if q[2] < q[3]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("crowntailsave.json").write_text(json.dumps(out) + "\n")
