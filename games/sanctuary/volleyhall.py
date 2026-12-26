import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from volleyfinishcheck import fast, keyboard, rows, run


def hall(q):
    start, n, g, d, swap = q
    v = bytearray(fast)
    v[2 * 14358 + 1] &= 252
    v[2 * 14360 + 1] &= 252
    for i in range(14331, 14400):
        k = i * 2
        v[k] &= 67
        v[k + 1] &= 67
        if i >= start and i < start + n * g and (i - start) % g == 0:
            v[k] |= d
            v[k + 1] |= 128
    if swap:
        v[2 * (start - 1) + 1] |= 2
        v[2 * (start + (n - 1) * g + 1) + 1] |= 1
    assert keyboard(v) == v
    return v


def test(q):
    v = hall(q)
    r = next(rows(run(v[:32066], False)))
    if not r[-1].startswith("WaitTicks(900,"):
        return
    e = next(rows(run(v + bytes(60), False)))
    return [-e[1], e[2], q, r[:17], e[:17]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(
            [14332, 14350, 14362, 14378],
            range(1, 14),
            [2, 3, 4, 6],
            [128, 132, 136],
            [0, 1],
        )
        if q[0] + (q[1] - 1) * q[2] < 14399
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(p[0] == -91 for p in out), out[:1])
    Path("volleyhall.json").write_text(json.dumps(out) + "\n")
