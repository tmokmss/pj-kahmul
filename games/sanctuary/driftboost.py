import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from driftcheck import new
from driftfall import drift
from run import rows, run
from select_run import compact


def boost(c):
    t, h, u, k = c
    b = drift((359, t, h, u, k))
    return b[:942] + new[942:]


def test(c):
    b = boost(c)
    a = next(rows(run(b[:942], False)))
    if a[2] < 256 and a[8] == 50 and "900," in a[-1].split("|")[0]:
        r = next(rows(run(b, False)))
        return -r[1], r[2], a[2], a[3], c


if __name__ == "__main__":
    cases = [
        c
        for c in product(range(387, 397), range(10, 20), range(414, 428), range(16, 25))
        if c[0] + c[1] < c[2]
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(cases),
        len(out),
        Counter(z[1] for z in out if z[0] == -91),
        out[:1],
        min(out, key=lambda z: z[2], default=None),
    )
    Path(".local/driftboost").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        Path("driftboost.txt").write_text(compact(boost(out[0][-1])))
