import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from relaywait import compact, keyboard, rows, run, wait

v = wait(1)


def fire(c):
    start, n, interval, delay = c
    w = v.copy()
    for j in range(5954, 5990):
        w[2 * j] &= 123
        w[2 * j + 1] &= 127
        if (
            j < 5966 - delay
            and j % 2 == 0
            or j in range(start, start + n * interval, interval)
        ):
            w[2 * j] |= 132 if j >= 5966 else 128
            w[2 * j + 1] |= 128
    assert keyboard(w) == w
    return w


def test(c):
    w = fire(c)
    r = next(rows(run(w[:12364], False)))
    if r[16] != 501:
        return
    t = next(p[0] for p in rows(run(w[:12364])) if p[16] == 501)
    q = next(rows(run(w[: 2 * t] + v[2 * 6183 :], False)))
    return -q[1], q[2], t, c


if __name__ == "__main__":
    cases = [
        c
        for c in product(range(5966, 5980), range(1, 7), [4, 5, 6, 7, 8], [0, 4, 8, 12])
        if c[0] + (c[1] - 1) * c[2] < 5990
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(r[0] for r in out), out[:3])
    Path(".local/relayfire").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        w = fire(out[0][-1])[: 2 * out[0][2]] + v[2 * 6183 :]
        n = next(r[0] for r in rows(run(w)) if r[1] == 91)
        Path("relayfire.txt").write_text(compact(w[: 2 * n]))
