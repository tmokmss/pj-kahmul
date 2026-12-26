import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crowncast import cast, compact, keyboard, rows, run

src = cast(0)


def swap(q):
    i, j, d = q
    z = bytearray(src)
    for k in range(14878, 14946):
        if k >= 14922:
            z[2 * k + 1] = (z[2 * k + 1] & 252) + (k == i) + 2 * (k == j)
        if k == d:
            z[2 * k] ^= 128
            z[2 * k + 1] ^= 128
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = swap(q)
    r = next(rows(run(z[: 2 * 14947], False)))
    if r[16] != 400:
        return
    e = next(rows(run(z, False)))
    return [-e[1], e[2], q, r[:17], e[:17]]


if __name__ == "__main__":
    jobs = [
        (i, j, d)
        for i, j in product(range(14922, 14939), range(14923, 14944))
        if i < j <= i + 6
        for d in [0, 14933, 14934, 14935, 14936, 14937, 14938, 14939]
    ]
    jobs += [(-1, -2, d) for d in range(14878, 14946)]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("crowneye-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("crowneye.txt").write_text(compact(swap(out[0][2])))
