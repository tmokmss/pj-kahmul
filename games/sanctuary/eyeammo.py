import random
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run import encode, rows, run

a = encode(Path("shaftpress.txt").read_text())


def edit(c):
    p, q, t, n = c
    b = bytearray(a)
    b[20753] = b[20965] = 0
    b[2 * p + 1] = 1
    b[2 * q + 1] = 2
    for i in range(t, t + n):
        b[2 * i] &= 127
    return b


def test(c):
    b = edit(c)
    b[2 * 11292 + 1] = 1
    r = next(rows(run(b[:22590], False)))
    if r[16] == 421 and r[11] == 10 and r[7] > 10:
        return -r[14], -r[7], r[12], r[3] // 512, r[4] // 512, c


if __name__ == "__main__":
    g = random.Random(785)
    cases = [(10376, q, 10390, 0) for q in range(10377, 10483)]
    cases += [
        (
            g.randint(10358, 10409),
            g.randint(10415, 10490),
            g.randint(10378, 10474),
            g.randint(0, 24),
        )
        for _ in range(1500)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(x[0] < 0 for x in out), out[:2])
    Path(".local/eyeammo").write_text(repr(out))
