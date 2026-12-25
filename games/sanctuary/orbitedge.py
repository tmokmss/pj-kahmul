import random

from orbitdirect import Path, ThreadPoolExecutor, direct, rows, run


def place(c):
    t, p, q, i, k, l = c
    b = direct(((1, 0, 0, t, 1), p, q))
    for j in range(i, i + k):
        b[2 * j] &= ~3
        if j < i + l:
            b[2 * j] |= 1
    return b


def test(c):
    b = place(c)
    r = next(rows(run(b[:22520], False)))
    if r[7]:
        return r[15], r[3] - r[17], r[4] - r[18], c


if __name__ == "__main__":
    g = random.Random(318)
    cases = [
        (
            g.randint(11175, 11180),
            g.randint(11192, 11203),
            g.randint(11243, 11254),
            g.randint(11214, 11231),
            g.randint(10, 38),
            g.randint(0, 3),
        )
        for _ in range(1800)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(x[0] <= 100 for x in out), out[:2])
    Path(".local/orbitedge").write_text(repr(out))
