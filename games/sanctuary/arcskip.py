import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from arcphase import compact, keyboard, phase, rows, run, w


def skip(case):
    (t, c), k, d = case
    v = phase(c)[: 2 * t] + w[2 * 6179 : 2 * 8924] + w[2 * (8924 + d) :] + bytes(200)
    i = 8838 + t - 6179
    if k != 2:
        v[2 * i] &= 127
        v[2 * i + 1] &= 127
    if k:
        for j in (i - 1, i + 1):
            v[2 * j + 1] &= 252
    assert keyboard(v) == v
    return v


def test(case):
    p = next(rows(run(skip(case), False)))
    return -p[1], p[2], case, p[0], p[7]


if __name__ == "__main__":
    best = [(t, c) for _, _, t, c, _ in json.loads(Path(".local/arcphase").read_text())]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, product(best, range(3), range(-1, 2))))
    print(len(out), sum(r[0] == -91 for r in out), out[:4])
    Path(".local/arcskip").write_text(json.dumps(out))
    if out[0][0] == -91:
        _, _, case, n, _ = out[0]
        Path("arcskip.txt").write_text(compact(skip(case)[: 2 * n]))
