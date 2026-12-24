from lower import Path, ThreadPoolExecutor, encode, random, rows, run

a = encode(Path("lastturn.txt").read_text())


def build(c):
    start, n, k, t, s, d = c
    b = bytearray(a[:13000])
    for i, j in [(start, start + n), (k, t), (s, 6500)]:
        for h in range(i, j):
            b[h * 2] &= 127
        b[2 * i + 1] = 1
        if j < 6500:
            b[2 * j + 1] = 2
    for h in range(6165, 6165 + abs(d)):
        b[2 * h] = (b[2 * h] & ~3) | (1 if d < 0 else 2)
    return b


def test(c):
    r = next(rows(run(build(c), False)))
    if r[7] and r[11] == 10:
        return -r[12], -r[13], -r[7], r[3] // 512, r[14], c


if __name__ == "__main__":
    g = random.Random(713)
    cases = [
        (
            g.randint(6119, 6153),
            g.randint(2, 26),
            g.randint(6182, 6215),
            g.randint(6218, 6238),
            g.randint(6240, 6410),
            g.randint(-12, 12),
        )
        for _ in range(1600)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    near = [z for z in out if z[3] <= 180]
    print(len(out), len(near), out[:2], near[:2])
    Path(".local/missilecharge").write_text(repr(out))
