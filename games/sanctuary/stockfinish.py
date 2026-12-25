import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import rows, run
from select_run import compact
from stockaim import aim

a = json.loads(Path(".local/stockaim").read_text())
src = [aim(z[-1]) for z in [a[0], a[1], a[5]]]


def finish(c):
    j, t, d, p = c
    b = src[j].copy()
    for i in range(10945, 11030):
        b[2 * i + 1] = int(i == t) + 2 * int(i == t + d)
        if i >= t:
            b[2 * i] = (1 if i == t + p else 2 if i == t + p + 1 else 0) | (
                128 if (i - t) % 2 == 0 else 0
            )
    return b


def test(c):
    r = next(rows(run(finish(c), False)))
    return -r[1], r[2], r[15], c


if __name__ == "__main__":
    cases = list(
        product(range(3), range(10946, 10964), [30, 32, 34, 36, 38, 40], [0, 1, 2, 3])
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(cases), Counter(z[0] for z in out), out[:2])
    Path(".local/stockfinish").write_text(json.dumps(out))
    if out[0][0] == -91:
        b = finish(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("stockfinish.txt").write_text(compact(b[: 2 * t]))
