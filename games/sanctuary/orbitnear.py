import random

from orbitlaunch import Path, ThreadPoolExecutor, make, rows, run
from orbitrush import options


def approach(c):
    idx, i, j, t, k = c
    b = make(options[idx][-1])
    for n in range(11072, 11132):
        b[2 * n] = (b[2 * n] & ~3) | (
            2 if n < 11072 + i else 1 if n >= 11108 + j else 0
        )
    for n in range(11132, 11203):
        b[2 * n + 1] = 0
        if n >= t:
            b[2 * n] = (b[2 * n] & ~13) | 2
        elif 11156 <= n < 11159:
            b[2 * n] = (b[2 * n] & ~3) | k
    return b


def test(c):
    r = next(rows(run(approach(c)[:22402], False)))
    if r[7] and r[4] <= 135 * 512 and r[12] == 1:
        return -r[3] // 512, r[4] // 512, -r[9], -r[7], c


if __name__ == "__main__":
    g = random.Random(758)
    cases = [
        (
            g.randrange(6),
            g.randint(0, 13),
            g.randint(-6, 12),
            g.randint(11158, 11181),
            g.randint(0, 2),
        )
        for _ in range(2100)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] < -285 for z in out), out[:2])
    Path(".local/orbitnear").write_text(repr(out))
