import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gatesync import sync
from run import rows, run


def foe(c):
    pair, t, n = c
    d = 3500 - pair[0][0]
    v = sync(*pair)
    for i in range(t - d, t - d + n):
        v[2 * i] &= 127
    return v


def test(c):
    v = foe(c)
    d = 3500 - c[0][0][0]
    a = next(rows(run(v[: 2 * (4860 - d)], False)))
    if a[3] < 1010 * 512 and a[7] >= 44 and a[12] == 3:
        e = next(rows(run(v, False)))
        return -e[1], e[2], a[3], a[14], c


if __name__ == "__main__":
    cases = {}
    for r, pair in json.loads(Path(".local/gatepath").read_text()):
        if r[3][1] == 724946:
            cases.setdefault((r[6][1], r[6][-1], pair[0][0]), pair)
    trials = list(
        product(
            list(cases.values())[:10], range(4651, 4745, 2), [2, 6, 12, 20, 30, 44, 65]
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, trials)))
    print(len(trials), len(out), out[:2])
    Path(".local/gatefoe").write_text(json.dumps(out))
