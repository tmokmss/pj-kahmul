import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import rows, run
from select_run import compact
from shelfpass import base, connect

z = next(
    z
    for z in json.loads(Path(".local/shelfjet").read_text())
    if z[2] == -41 and z[0] <= 672 * 512
)


def arm(c):
    d, j, p, t, a = c
    b = connect((z, d, j))
    for i in range(5235, 5373 - d):
        b[2 * i + 1] = 1 if i == t else 0
        b[2 * i] = b[2 * i] & 127 | 128 * int((i + p) % 2 == 0 and i < t - a)
    return b


def sync(c, t):
    return arm(c)[: 2 * (1944 + t)] + base[10928:]


def test(c):
    b = arm(c)
    r = next(rows(run(b[: 2 * (5466 - c[0])], False)))
    if "901," in r[-1][:27] and r[7] >= 41 and r[12] == 1:
        e = next(rows(run(sync(c, r[2]), False)))
        return -e[1], e[2], e[3] // 512, r[2], r[3], c


if __name__ == "__main__":
    cases = list(
        product(
            range(9, 13), range(-1, 4), range(2), range(5341, 5355, 2), [0, 3, 8, 15]
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[0] for z in out), out[:2])
    Path(".local/shelfarm").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        Path("shelfarm.txt").write_text(compact(sync(out[0][-1], out[0][3])))
