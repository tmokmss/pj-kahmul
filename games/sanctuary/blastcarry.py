import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastrock import move
from run import rows, run


def carry(c):
    start, end, again = c
    v = move((2349, 2398))
    for i in range(2407, 2523):
        v[2 * i] = (v[2 * i] & ~64) + 64 * (
            start <= i < end or again <= i < again + 3 or again + 4 <= i < again + 54
        )
    return v


def test(c):
    v = carry(c)
    r = next(rows(run(v[:4984], False)))
    if r[7] < 40 or r[3] <= 1886 * 512:
        return
    a = next(rows(run(v[:6358], False)))
    if a[1] != 82:
        return c, r[:9], a[:9], None
    t = next(x[0] for x in rows(run(v[:6358])) if x[1] == 82)
    e = next(rows(run(v[: t * 2] + v[6358:], False)))
    return c, r[:9], a[:9], [t, e[1], e[2]]


if __name__ == "__main__":
    cases = list(product(range(2407, 2421), range(2435, 2449), range(2449, 2461)))
    with ThreadPoolExecutor(6) as pool:
        out = list(filter(None, pool.map(test, cases)))
    print(
        len(cases),
        len(out),
        Counter(x[2][1] for x in out),
        sorted(x[-1] for x in out if x[-1])[:3],
    )
    Path("blastcarry.json").write_text(json.dumps(out) + "\n")
