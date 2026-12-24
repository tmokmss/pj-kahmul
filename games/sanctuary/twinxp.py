from shaft import Path, ThreadPoolExecutor, a, random, rows, run

ref = next(rows(run(a[:1608], False)))


def line(c):
    start, k, s, t, j, m = c
    b = bytearray(a[:1608])
    for i in range(640, 702):
        b[2 * i] &= 64
        b[2 * i] |= (
            1 if start <= i < start + k or i >= j else (2 if t <= i < t + m else 0)
        )
    b[2 * s] = 193
    b[2 * t] = 130
    b[2 * (s + 1) + 1] = 2
    b[2 * (t - 1) + 1] = 1
    b[2 * (t + 1) + 1] = 2
    return b


def test(c):
    r = next(rows(run(line(c), False)))
    return (
        -r[12],
        -r[13],
        sum(abs(x - y) for x, y in zip(r[3:7], ref[3:7])),
        r[3] // 512,
        r[4] // 512,
        c,
    )


if __name__ == "__main__":
    g = random.Random(728)
    cases = [
        (
            g.randint(642, 662),
            g.randint(1, 9),
            g.randint(658, 666),
            g.randint(670, 678),
            g.randint(666, 683),
            g.randint(1, 13),
        )
        for _ in range(3600)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(out[:3], sum(z[0] == -2 for z in out), [z for z in out if not z[2]][:2])
    Path(".local/twinxp").write_text(repr(out))
