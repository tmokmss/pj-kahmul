import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from rockdoor import fast, starts
from run import rows, run
from select_run import compact


def rise(c):
    k, j, h, b, d = c
    v = bytearray(starts[k][: 2 * (2625 - d)])
    for i in range(2588, 2625 - d):
        v[2 * i] = (
            (v[2 * i] & 128)
            + 2 * (i < 2591 or i >= b)
            + 64 * (j <= i < j + h or i >= b)
        )
    return v + fast[5250:]


def test(c):
    v = rise(c)
    a = next(rows(run(v[:6358], False)))
    if a[1] != 82 or a[2] >= 1830:
        return
    t = next(r[0] for r in rows(run(v[:6358])) if r[1] == 82)
    e = next(rows(run(v[: 2 * t] + fast[6358:], False)))
    return -e[1], e[2], t, c


if __name__ == "__main__":
    assert rise((0, 2589, 1, 2601, 0)) == fast
    cases = [
        c
        for c in product(
            range(2), range(2588, 2592), range(1, 10), range(2595, 2603), range(1, 6)
        )
        if c[1] + c[2] < c[3]
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(x[0] == -91 for x in out), out[:3])
    Path(".local/rockrise").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        _, _, t, c = out[0]
        Path("rockrise.txt").write_text(compact(rise(c)[: 2 * t] + fast[6358:]))
