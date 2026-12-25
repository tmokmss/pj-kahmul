import random
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from ceilingcheck import best
from run import encode, rows, run


def fall(c):
    t, j, k, h, q = c
    b = bytearray(best[: 2 * t] + encode(f"rjf{j} rf{k} rjf{h} r df60"))
    if q:
        n = t + j + k + h + 1
        for i in range(q):
            b[2 * (n + i)] |= 64
    return b[:5820]


def test(c):
    r = next(rows(run(fall(c), False)))
    if r[7] >= 40 and "901," in r[-1].split("|")[0]:
        return r[2], r[3] // 512, -r[8], c


if __name__ == "__main__":
    g = random.Random(432)
    cases = [
        (
            g.randint(2815, 2826),
            g.randint(8, 24),
            g.randint(1, 6),
            g.randint(33, 49),
            g.choice([0, 3, 8, 20]),
        )
        for _ in range(2200)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(x[0] for x in out), out[:2])
    Path(".local/hilldrop").write_text(repr(out))
