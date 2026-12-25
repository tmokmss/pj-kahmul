import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from headfinal import final
from run import rows, run
from select_run import compact


def hop(c):
    t, i, h, k = c
    b = final((t, 34, 3, 1))
    for s in range(i, i + h + 1 + k):
        b[2 * s] = (b[2 * s] & 128) | 1 | (64 if s != i + h else 0)
    return b


def test(c):
    r = next(rows(run(hop(c), False)))
    return -r[1], r[15], r[2], r[3], c


if __name__ == "__main__":
    cases = list(
        product(
            [10956, 10960, 10964], range(10958, 11012, 2), [1, 2, 4, 8], [0, 2, 5, 9]
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter(z[0] for z in out), out[:1])
    Path(".local/headhop").write_text(json.dumps(out))
    if out[0][0] == -91:
        b = hop(out[0][-1])
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("headhop.txt").write_text(compact(b[: 2 * n]))
