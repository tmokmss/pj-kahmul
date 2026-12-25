import random

from eyeorigin import Counter, Path, ThreadPoolExecutor, build, score


def focus(c):
    k, t, n, d, p, q = c
    b = build(k)
    for i in range(10260, 10330):
        b[2 * i + 1] = 0
    if p:
        b[2 * p + 1] = 1
        b[2 * q + 1] = 2
    for i in range(t, t + n):
        b[2 * i] = (b[2 * i] & ~12) | d
    return b


def test(c):
    return *score(focus(c)), c


if __name__ == "__main__":
    g = random.Random(414)
    cases = [
        (
            g.choice([133, 134, 139, 140, 140, 141, 142]),
            g.randint(10192, 10465),
            g.randint(1, 32),
            g.choice([0, 4, 8]),
            p,
            p + g.randint(2, 14),
        )
        for p in g.choices([0, 10269, 10269, 10270, 10268, 10271], k=1900)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(Counter(z[0:2] for z in out), out[:2])
    Path(".local/eyefocus").write_text(repr(out))
