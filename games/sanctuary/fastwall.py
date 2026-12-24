from fastpair import Path, ThreadPoolExecutor, a, burst, encode, random, rows, run

b = burst((5034, 6, 16, 14, 16))
for x in range(5040, 5090):
    b[2 * x] &= 127
b[2 * 5040 + 1] = 2
b += a[10180:10632]


def travel(c):
    j, i, n, t, k, h, l, z = c
    return b + encode(
        f"lf{i - 5316 - j - 1} lj{j} l ljf{n} lf{t} ljf{k} l ljf{h} lf{l} ljf{z} l ljf60 lf100"
    )


def test(c):
    r = next(rows(run(travel(c)[: 2 * 5680], False)))
    if r[7] and r[3] // 512 < 550:
        return r[2], r[3] // 512, r[4] // 512, -r[7], r[11], c


if __name__ == "__main__":
    g = random.Random(458)
    cases = [
        (
            g.randint(1, 12),
            g.randint(5471, 5476),
            g.randint(33, 50),
            g.randint(5, 32),
            g.randint(1, 21),
            g.randint(20, 50),
            g.randint(1, 27),
            g.randint(1, 24),
        )
        for _ in range(2100)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:2])
    Path(".local/fastwall").write_text(repr(out))
