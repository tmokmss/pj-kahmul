import random

from maxlevel import Path, ThreadPoolExecutor, join, rows, run

src = join()


def route(c):
    i, j, k, l = c
    b = src.copy()
    for s, n in [(i, j), (k, l)]:
        for x in range(s + 72, s + 72 + n):
            b[2 * x] &= 127
    return b


def test(c):
    r = next(rows(run(route(c)[:13144], False)))
    return -r[7] if r[3] < 180 * 512 else 0, r[3] // 512, r[4] // 512, r[7], c


if __name__ == "__main__":
    g = random.Random(201)
    cases = [
        (
            g.randint(4960, 5003),
            g.randint(0, 16),
            g.randint(5250, 5590),
            g.randint(1, 65),
        )
        for _ in range(1200)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(out[:3], sum(z[0] < 0 for z in out))
    Path(".local/maxgate").write_text(repr(out))
