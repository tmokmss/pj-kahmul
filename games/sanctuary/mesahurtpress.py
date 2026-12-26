import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahurteye import base
from run import rows, run


def press(q):
    i, j, k, n = q
    v = bytearray(base)
    for t in range(11494, 11532):
        b = 64 * (i <= t < i + j or k <= t < k + n)
        v[2 * t] = v[2 * t] & 191 | b
        v[2 * t + 1] = v[2 * t + 1] & 191 | b
    return bytes(v)


def test(q):
    v = press(q)
    r = next(rows(run(v[: 2 * 11794], False)))
    if r[7] < 21:
        return
    return [
        -r[1],
        r[15],
        q,
        r[:17],
        next(rows(run(v, False)))[:17] if r[1] == 85 else None,
    ]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(
            range(11494, 11502), range(1, 6), range(11500, 11524, 2), [1, 3, 5, 10]
        )
        if q[0] + q[1] < q[2]
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -85 for t in out), out[:1])
    Path("mesahurtpress.json").write_text(json.dumps(out) + "\n")
