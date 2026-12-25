import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gatefoe import foe
from run import rows, run


def arch(c):
    p, n, j, k = c
    v = foe((p, 4651, n))
    d = 3500 - p[0][0]
    for i in range(4754, 4780):
        v[2 * (i - d)] = v[2 * (i - d)] & 191 | 64 * (j <= i < j + k or i > j + k)
    return v


def test(c):
    v = arch(c)
    d = 3500 - c[0][0][0]
    a = next(rows(run(v[: 2 * (4860 - d)], False)))
    if a[3] < 1040 * 512:
        e = next(rows(run(v, False)))
        return -e[1], -a[12], e[2], a[3], a[14], c


if __name__ == "__main__":
    cases = {}
    for r, pair in json.loads(Path(".local/gatepath").read_text()):
        if r[3][1] == 724946:
            cases.setdefault((r[6][1], r[6][-1]), pair)
    trials = list(
        product(cases.values(), [0, 2, 6, 12, 24, 40], range(4756, 4771), range(1, 9))
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, trials)))
    print(len(trials), len(out), out[:2])
    Path(".local/gatearch").write_text(json.dumps(out))
