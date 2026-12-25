import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from lid import compact, encode, keyboard, rows, run, v


def insert(c):
    start, n, period, aim = c
    b = v.copy()
    for j in reversed(range(start, start + n * period, period)):
        k = j * 2
        b[k] |= 32
        b[k + 1] |= 16
        b[k + 2] = (aim or b[k + 2]) | 128 | 32
        b[k + 3] |= 144
        b[k + 4 : k + 4] = encode(". e")
        b[k + 2 : k + 2] = encode(". e")
    assert keyboard(b) == b
    return b


def test(c):
    b = insert(c)
    end = 9501 + 4 * c[1]
    p = next(rows(run(b[: 2 * end], False)))
    if p[16] != 222:
        return
    a = list(rows(run(b[: 2 * (end + 5)])))
    r = next(r for r in a[9480:] if r[16] == 222)
    t = r[0]
    q = next(rows(run(b[: 2 * t] + v[19004:] + bytes(200), False)))
    return -q[1], q[2], r[2], a[t + 2][15], t, c


if __name__ == "__main__":
    cases = [
        c
        for c in product(range(9464, 9499, 2), range(1, 10), [2, 4, 6, 8], [0, 1, 2])
        if c[0] + (c[1] - 1) * c[2] < 9499 and (c[1] > 1 or c[2] == 2)
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter((r[0], r[2]) for r in out), out[:3])
    Path(".local/lidmenu").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        _, _, _, _, t, c = out[0]
        b = insert(c)[: 2 * t] + v[19004:] + bytes(200)
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("lidmenu.txt").write_text(compact(b[: 2 * n]))
