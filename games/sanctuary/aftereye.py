import random
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run import encode, rows, run

base = encode(Path("hilltight.txt").read_text())


def attack(c):
    p, q, t, h, k, s, d = c
    b = bytearray(base)
    for i in range(9772, 9865):
        b[2 * i] = (1 if (i - t + s) % h < k and i >= t else 2) | (
            128 if (i + d) % 2 == 0 else 0
        )
        b[2 * i + 1] = 1 if i == p else 2 if i == q else 0
    return b


def test(c):
    b = attack(c)
    probe = b[:19744] + encode("p")
    r = next(rows(run(probe, False)))
    if r[16] == 222 and r[11] == 10:
        return -r[14], r[15], c


if __name__ == "__main__":
    g = random.Random(1005)
    cases = [
        (
            g.randint(9774, 9795),
            g.randint(9810, 9862),
            g.randint(9772, 9794),
            4,
            g.choice([1, 1, 2, 3]),
            g.randrange(4),
            g.randrange(2),
        )
        for _ in range(1750)
    ]
    cases.extend((9780, q, 9775, 4, 1, 3, 1) for q in range(9810, 9863))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(cases),
        len(out),
        Counter(x[0] for x in out),
        out[:1],
        min(out, key=lambda x: x[1], default=None),
    )
    Path(".local/aftereye").write_text(repr(out))
