import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from headjoin import join
from run import rows, run
from select_run import compact


def change(c):
    z, t, h = c
    b = join(z)
    for i in range(t, t + h):
        b[2 * i] &= 127
    return b


def test(c):
    b = change(c)
    a = next(rows(run(b[:20220], False)))
    if a[7] >= 20 and a[9] > 95:
        r = next(rows(run(b, False)))
        return -r[1], r[2], a[7], a[9], c


if __name__ == "__main__":
    zs = [
        e[-1]
        for e in json.loads(Path(".local/headjoin").read_text())
        if e[2] == 95081 and e[-1][0] == 9246 and e[-1][-1][2] == 11
    ]
    cases = list(product(zs, range(9848, 10093, 3), [3, 7, 12, 21, 34, 50, 77, 104]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[0] for z in out), out[:1])
    Path(".local/headgreen").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        Path("headgreen.txt").write_text(compact(change(out[0][-1])))
