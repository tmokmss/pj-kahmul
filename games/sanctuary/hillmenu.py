from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from ceilingcheck import best
from run import encode, rows, run


def dash(c):
    t, h, i = c
    start = encode("rjsi . e" if i else "rjs r")
    return (best[: 2 * t] + start + encode(f"rjf{h} rf90"))[: 2 * (2779 + 2 * i)]


def test(c):
    r = next(rows(run(dash(c), False)))
    if r[7] >= 40 and r[2] == 1780:
        return -r[3], r[4] // 512, r[8], r[10] & 8, c


if __name__ == "__main__":
    cases = list(product(range(2690, 2715), range(24, 51), range(2)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    for i in range(2):
        a = [z for z in out if z[-1][-1] == i]
        print(len(a), sum(x[0] < -2110 * 512 for x in a), a[:2])
    Path(".local/hillmenu").write_text(repr(out))
