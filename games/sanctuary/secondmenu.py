from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from ceilingcheck import best
from run import encode, rows, run
from select_run import compact


def change(c):
    t, h, k, p = c
    b = bytearray(best[: 2 * t] + encode("rjsi . e") + encode(f"rj{h} r{k}"))
    for i in range(t + 3 + p, len(b) // 2, 2):
        b[2 * i] |= 128
    return b


def test(c):
    b = change(c)
    r = next(rows(run(b, False)))
    if r[7] >= 40 and r[10] & 8 and r[2] <= 1446:
        z = next(rows(run(b + best[4410:], False)))
        return r[2], -r[3], r[5], z[1], z[2], c


if __name__ == "__main__":
    cases = [
        c
        for c in product(range(2152, 2159), range(34, 51), range(4, 13), range(2))
        if sum(c[:3]) <= 2204
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(cases),
        len(out),
        Counter(x[3] for x in out),
        sorted(out, key=lambda x: x[1])[:2],
    )
    wins = sorted((z[4], z[-1]) for z in out if z[3] == 91)
    print(len(wins), wins[:2])
    Path(".local/secondmenu").write_text(repr(out))
    if wins and wins[0][0] < 6745:
        Path("secondmenu.txt").write_text(compact(change(wins[0][-1]) + best[4410:]))
