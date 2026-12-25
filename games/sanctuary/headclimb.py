import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from headfinal import final
from run import rows, run
from select_run import compact


def climb(c):
    x, y, z, t = c
    b = final((t, 34, 3, 1))
    for i in range(10850, 10948):
        k = (
            4
            if i < 10860 + x
            else 6
            if i < 10884
            else 64
            if i < 10908 + y
            else 6
            if i < 10911 + y
            else 68
            if i < 10928 + z
            else 65
        )
        b[2 * i] = (b[2 * i] & 128) | k
    return b


def test(c):
    r = next(rows(run(climb(c), False)))
    return -r[1], r[15], r[2], r[3], c


if __name__ == "__main__":
    cases = list(product(range(-4, 5), range(-3, 5), range(-4, 5), [10962, 10964]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter(z[0] for z in out), out[:1])
    Path(".local/headclimb").write_text(json.dumps(out))
    if out[0][0] == -91:
        b = climb(out[0][-1])
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("headclimb.txt").write_text(compact(b[: 2 * n]))
