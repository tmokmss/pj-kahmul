import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crowntailalign import align
from run import rows, run

sources = list(
    {
        tuple(t[5]): t[2]
        for t in json.loads(Path("crowntailalign.json").read_text())
        if t[1] <= 107
    }.values()
)


def swap(q):
    p, a, b, d, skip = q
    v = bytearray(align(p))
    v[2 * a + 1] |= d
    v[2 * b + 1] |= 3 - d
    if skip:
        for j in range(a + 1, b + 1):
            v[2 * j] &= 127
            v[2 * j + 1] &= 127
    return bytes(v)


def test(q):
    v = swap(q)
    r = next(rows(run(v[:30622], False)))
    if not r[7]:
        return
    hp = [
        max(0, int(s.split(",")[3]) - 899)
        for s in r[-1].split("|")
        if s.startswith("342,")
    ]
    if len(hp) != 8:
        return
    e = next(rows(run(v, False)))[:17] if r[16] >= 400 else []
    return [-r[16], sum(hp), q, hp, r[:17], e]


if __name__ == "__main__":
    jobs = list(
        product(
            sources, range(15162, 15170), range(15170, 15179), [1, 2], [True, False]
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(bool(t[-1]) for t in out), out[:1])
    Path("crowntailxp.json").write_text(json.dumps(out) + "\n")
