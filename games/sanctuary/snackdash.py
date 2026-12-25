from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product

from run import Path, encode, rows, run

base = encode(Path("hilltight.txt").read_text())


def dash(c):
    t, i, h, d = c
    start = encode("rji . e" if i else "rj r")
    b = bytearray(base[: 2 * t] + start + encode(f"rj{h} r100"))
    for n in range(t + d, len(b) // 2, 2):
        if n == t or n >= t + len(start) // 2:
            b[2 * n] |= 128
    return b[: 2 * (4164 + 2 * i)]


def test(c):
    r = next(rows(run(dash(c), False)))
    return -r[3], -r[7], r[4] // 512, r[2], c


if __name__ == "__main__":
    cases = list(product(range(4079, 4124), range(2), range(18, 51, 4), range(2)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    for i in range(2):
        a = [z for z in out if z[-1][1] == i]
        print(
            len(a), Counter(z[3] for z in a), sum(z[0] <= -1790 * 512 for z in a), a[:2]
        )
    Path(".local/snackdash").write_text(repr(out))
