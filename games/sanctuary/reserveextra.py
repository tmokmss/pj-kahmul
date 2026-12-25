import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from reservefall import fall
from run import rows, run


def extra(c):
    mask, t, n, k = c
    b = fall((mask, 2, 5))
    for i in range(t, t + n * k, k):
        b[2 * i] |= 128
        if i < 1085:
            b[2 * i - 1] = 2
            b[2 * i + 1] = 1
    return b


def test(c):
    b = extra(c)
    r = next(rows(run(b[:11020], False)))
    if r[3] // 512 == 451:
        a = next(rows(run(b, False)))
        return -a[1], a[15], a[2], r[7], c


if __name__ == "__main__":
    cases = [
        c
        for c in product([3, 6], range(1036, 1148, 3), range(1, 6), [3, 6, 12, 16])
        if c[1] + (c[2] - 1) * c[3] < 1150
        and not c[1] <= 1085 <= c[1] + (c[2] - 1) * c[3]
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[0] for z in out), out[:2])
    Path(".local/reserveextra").write_text(json.dumps(out))
