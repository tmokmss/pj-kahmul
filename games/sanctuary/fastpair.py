from midlane import Path, ThreadPoolExecutor, a, encode, random, re, rows, run


def burst(c):
    i, j, k, t, u = c
    b = bytearray(a[: 2 * i] + encode(f"l{j} lj{k} l{t} lj{u} l70"))
    for n in range(5016, len(b) // 2):
        b[2 * n + 1] = 0
        b[2 * n] &= 127
    b[2 * 5016 + 1] = 1
    for n in range(i, len(b) // 2, 2):
        b[2 * n] |= 128
    return b[: 2 * 5090]


def test(c):
    b = burst(c)
    r = next(rows(run(b, False)))
    m = re.search("322,672,200,([0-9]+),([0-9]+)", r[-1])
    if m and r[7] and r[11] == 10:
        return -int(m[2]), int(m[1]), -r[14], r[4] // 512, c


if __name__ == "__main__":
    g = random.Random(645)
    cases = [
        (
            g.randint(5019, 5036),
            g.randint(1, 13),
            g.randint(1, 18),
            g.randint(1, 15),
            g.randint(1, 16),
        )
        for _ in range(2000)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] == -2 for z in out), out[:2])
    Path(".local/fastpair").write_text(repr(out))
