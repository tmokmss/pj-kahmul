import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from relayfire import compact, keyboard, rows, run, v


def shoot(c):
    b, h, e, k = c
    w = v.copy()
    for j in range(6065, 6156):
        f = 64 if b <= j < b + h or b + h < j < e else 0
        w[2 * j] = (w[2 * j] & 191) | f
        w[2 * j + 1] = (w[2 * j + 1] & 191) | f
    for j in range(6158, 6175, 2):
        w[2 * j + 1] &= 252
        if (k >> ((j - 6158) // 4)) & 1:
            w[2 * j + 1] |= 1 if j % 4 == 2 else 2
    assert keyboard(w) == w
    return w


def test(c):
    w = shoot(c)
    r = next(rows(run(w[:12364], False)))
    if r[16] != 501:
        return
    t = next(p[0] for p in rows(run(w[:12364])) if p[16] == 501)
    q = next(rows(run(w[: 2 * t] + v[2 * 6183 :], False)))
    return -q[1], q[2], t, c


if __name__ == "__main__":
    cases = list(
        product(
            range(6070, 6086, 2),
            [1, 2, 4, 6],
            range(6126, 6155, 3),
            [0, 1, 3, 5, 7, 9, 11, 15],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(r[0] for r in out), out[:3])
    Path(".local/relaypress").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        w = shoot(out[0][-1])[: 2 * out[0][2]] + v[2 * 6183 :]
        n = next(r[0] for r in rows(run(w)) if r[1] == 91)
        Path("relaypress.txt").write_text(compact(w[: 2 * n]))
