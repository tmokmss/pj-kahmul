from missilecharge import Path, ThreadPoolExecutor, a, encode, random, rows, run


def line(i, j, k):
    return a[: 2 * i] + encode(f"r{j} l{k} d320")


def build(c):
    i, j, k, t, h = c
    b = bytearray(line(i, j, k)[:2124])
    b[2 * 821 + 1] = 2
    for n in range(4):
        b[2 * (t + 48 * n)] |= 128
    for x in range(1018, 1018 + h):
        b[2 * x] = 1
    return b


def test(c):
    r = next(rows(run(build(c), False)))
    return -r[12], -r[13], -r[14], r[3] // 512, r[4] // 512, c


if __name__ == "__main__":
    g = random.Random(42)
    cases = [
        (
            g.randint(792, 826),
            g.randint(17, 44),
            g.randint(1, 20),
            g.randint(836, 865),
            g.randint(20, 40),
        )
        for _ in range(2800)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(sum(z[0] < -1 for z in out), out[:4])
    Path(".local/shaft").write_text(repr(out))
