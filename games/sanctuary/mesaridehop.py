import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesaride import ride, rows, run


def hop(q):
    shot, i, j, n = q
    v = bytearray(ride((shot, j, n, 0)))
    if i:
        v[2 * i : 2 * i + 2] = bytes((65, 64))
    return bytes(v)


def test(q):
    r = next(rows(run(hop(q), False)))
    if r[7] < 41 or r[11] != 10 or "322,864,184,966,2" not in r[-1]:
        return
    return [-r[12], -r[13], q, r[:15]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product([0, 1], range(9354, 9365), range(9357, 9374), range(4, 16))
        if q[1] + 1 < q[2]
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -3 for t in out), out[:1])
    Path("mesaridehop.json").write_text(json.dumps(out) + "\n")
