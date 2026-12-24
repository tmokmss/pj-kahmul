import random

from combat import foe
from maxeye import Path, ThreadPoolExecutor, fire, rows, run

a = fire((10135, 37, 1))


def dodge(c):
    i, j, k, l = c
    b = a.copy()
    for t, n in ((i, j), (k, l)):
        for x in range(t, t + n):
            b[2 * x] &= 127
    return b


def test(c):
    r = next(rows(run(dodge(c)[: 2 * 10875], False)))
    if r[7] and r[16] in (313, 400, 401):
        return len(foe(r, 3)), -r[7], r[16], c


if __name__ == "__main__":
    g = random.Random(731)
    cases = [
        (
            g.randint(9570, 9700),
            g.randint(1, 55),
            g.randint(10310, 10552),
            g.randint(1, 64),
        )
        for _ in range(1600)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:3])
    Path(".local/maxdrops").write_text(repr(out))
