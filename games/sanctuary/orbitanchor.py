import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitjetcheck import best
from run import rows, run


def anchor(q):
    stop, reverse, n = q
    v = bytearray(best)
    for i in range(14609, 14632):
        v[2 * i] = (v[2 * i] & 252) + (
            1 if i < stop else 2 if reverse <= i < reverse + n else 0
        )
    return bytes(v)


def test(q):
    z = anchor(q)
    r = next(rows(run(z[: 2 * 15134], False)))
    if r[16] != 301 or not 55500 < r[17] < 63398:
        return
    frames = max(1, 1 + (r[17] - 56832) // 938)
    return [frames, r[17], q, r[:20]]


if __name__ == "__main__":
    jobs = [
        (i, i + d, n)
        for i, d, n in product(range(14610, 14626), range(8), range(1, 10))
        if i + d + n <= 14632
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), len({t[1] for t in out}), out[:1])
    Path("orbitanchor.json").write_text(json.dumps(out) + "\n")
