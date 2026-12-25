import random
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run
from snackdash import dash


def turn(c):
    h, t, k, j, d = c
    b = dash((4099, 0, h, 0))[: 2 * t]
    return b + encode(f"ldf{k} ljf{j} l ljf{d} lf180")


def test(c):
    r = next(rows(run(turn(c)[:8684], False)))
    if r[7] and "900," in r[-1].split("|")[0]:
        return r[2], -r[7], r[3] // 512, c


if __name__ == "__main__":
    g = random.Random(1551)
    cases = [
        (
            g.choice((46, 50)),
            g.randint(4148, 4164),
            g.randint(43, 130),
            g.randint(1, 12),
            g.randint(23, 50),
        )
        for _ in range(1800)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(out),
        Counter(z[1] for z in out),
        out[:1],
        [z for z in out if z[1] <= -14][:1],
    )
    Path(".local/snackturn").write_text(repr(out))
