import random

from orbitcheck import Counter, Path, ThreadPoolExecutor, new, rows, run


def place(c):
    t, p, q, k, h, d = c
    b = bytearray(new)
    for n in range(9858, 9951):
        b[2 * n] = (128 if (n + d) % 2 == 0 else 0) | (
            2 if n < t or n >= t + k else 1 if n == t else 0
        )
        b[2 * n + 1] = 0
    for n in range(p, q, h):
        b[2 * n + 1] = 1
        b[2 * (min(n + h - 2, q)) + 1] = 2
    return b


def test(c):
    r = next(rows(run(place(c)[:19896], False)))
    return -int(r[16] in (220, 221, 222)), r[15], r[16], r[3] // 512, r[4] // 512, c


if __name__ == "__main__":
    g = random.Random(839)
    cases = [
        (
            g.randint(9858, 9918),
            g.randint(9858, 9888),
            g.randint(9895, 9948),
            g.randint(4, 90),
            g.choice([4, 6, 8, 10, 12, 100]),
            g.randrange(2),
        )
        for _ in range(1650)
    ]
    cases += [(t, 9860, 9860, k, 4, 0) for t in range(9858, 9949) for k in (0, 80)]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(
        len(out),
        Counter(z[2] for z in out),
        out[:2],
        min(z for z in out if z[-1][1] == z[-1][2]),
    )
    Path(".local/earlyeye").write_text(repr(out))
