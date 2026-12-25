from ast import literal_eval
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import rows, run
from select_run import compact
from snackdash import base
from snackexit import leave


def fight(c):
    z, d = c
    b = leave(z)
    return b[: 2 * (6345 + d)] + base[2 * 6354 :]


def test(c):
    b = fight(c)
    r = next(rows(run(b[: 2 * 6501], False)))
    if r[16] != 501:
        return
    lo, hi = 6470, 6501
    while lo < hi:
        mid = (lo + hi) // 2
        if next(rows(run(b[: 2 * mid], False)))[16] == 501:
            hi = mid
        else:
            lo = mid + 1
    if lo >= 6501:
        return
    b = b[: 2 * lo] + base[13002:]
    e = next(rows(run(b, False)))
    return -e[1], e[2], lo, e[7], c


if __name__ == "__main__":
    cases = literal_eval(Path(".local/snackexit").read_text())
    unique = {}
    for z in cases:
        r = next(rows(run(leave(z[-1])[:12670], False)))
        unique.setdefault(tuple(r[3:15]) + (r[-1],), z[-1])
    cases = list(product(unique.values(), range(-14, 6)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[0] for z in out), out[:1])
    Path(".local/snackpress").write_text(repr(out))
    if out:
        _, _, t, _, c = out[0]
        b = fight(c)[: 2 * t] + base[13002:]
        end = next((r[0] for r in rows(run(b)) if r[1] == 91), t)
        Path("snackpress.txt").write_text(compact(b[: 2 * end]))
