import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from driftjoin import join
from run import rows, run
from select_run import compact


def cap(c):
    z, e, l, h, r = c
    b = bytearray(join(z))
    d = 262 - z[0]
    for i in range(600, 638):
        b[2 * (i - d)] = 66 if i < e else 2 if i < l else 1 if i < l + h else 0
    for i in range(640, 655):
        b[2 * (i - d)] = 1 if i < r else 2
    return b


def test(c):
    b = cap(c)
    r = next(rows(run(b[: 2 * (1050 + c[0][0] - 262)], False)))
    if r[13] == 41 and r[14] == 28 and r[7] >= 45:
        a = next(rows(run(b, False)))
        return -a[1], a[2], r[3], r[4], c


if __name__ == "__main__":
    opts = [
        z[-1]
        for z in json.loads(Path(".local/driftjoin").read_text())
        if z[-1][0] < 262 and z[-1][4] == 50
    ]
    cases = list(
        product(opts, range(604, 611), range(613, 620), range(6, 11), [645, 647, 649])
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[0] for z in out), out[:1])
    Path(".local/driftcap").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        Path("driftcap.txt").write_text(compact(cap(out[0][-1])))
