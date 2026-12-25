import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from phaseaim import aim
from run import rows, run
from select_run import compact


def finish(c):
    k, t, w, h = c
    v = aim((9959, 3, 4))
    if k:
        v[2 * 10380 + 1] = 1
        v[2 * (10380 + k) + 1] = 2
        for i in range(10380, 10381 + k):
            v[2 * i] &= 127
    for i in range(10713, 10783):
        v[2 * i + 1] = int(i == t) + 2 * int(i == t + w)
        if i >= t:
            v[2 * i] = 128 * ((i - t) % 2 == 0) + (
                1 if i < t + h else 2 if i == t + h else 0
            )
    return v


def test(c):
    v = finish(c)
    e = next(rows(run(v, False)))
    return -e[1], e[2], e[15], c


if __name__ == "__main__":
    cases = list(product(range(6), range(10716, 10727), range(32, 41, 2), [1, 3, 5]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(cases), Counter(r[0] for r in out), out[:2])
    Path(".local/phasefinish").write_text(json.dumps(out))
    if out[0][0] == -91 and out[0][1] < 6490:
        v = finish(out[0][-1])
        t = next(r[0] for r in rows(run(v)) if r[1] == 91)
        Path("phasefinish.txt").write_text(compact(v[: 2 * t]))
