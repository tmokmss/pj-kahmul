import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from reservewarm import warm
from run import rows, run
from select_run import compact


def four(c):
    h, n, d, k = c
    b = warm((15, 5, h, n))
    for j in range(3):
        t = 890 + 48 * j
        if k & (1 << j):
            b[2 * t + 1] = 2
            b[2 * (t + d) + 1] = 1
    return b


def test(c):
    b = four(c)
    a = next(rows(run(b[:2100], False)))
    if a[13] == 41:
        r = next(rows(run(b, False)))
        return -r[1], r[2], a[14], c


if __name__ == "__main__":
    cases = list(product([1, 2, 3], range(5), range(1, 6), range(1, 8)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[0] for z in out), out[:2])
    Path(".local/reservefour").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        Path("reservefour.txt").write_text(compact(four(out[0][-1])))
