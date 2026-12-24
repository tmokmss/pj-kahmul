from midlane import Path, ThreadPoolExecutor, a, encode, random, re, rows, run


def build(c):
    i, j, k, l, t, m = c
    b = bytearray(a[: 2 * i] + encode(f"lj l3 luj10 lf{j} lj{k} l{l} luj{t} lf{m}"))
    b[2 * i + 1] = 1
    return b


def test(c):
    b = build(c)
    r = next(rows(run(b, False)))
    m = re.search("322,672,136,([0-9]+),([0-9]+)", r[-1])
    if m and r[7]:
        return -int(m[2]), int(m[1]), -r[14], len(b) // 2, c


if __name__ == "__main__":
    g = random.Random(564)
    cases = [
        (
            5334,
            g.randint(36, 56),
            g.randint(1, 10),
            g.randint(1, 4),
            g.randint(6, 20),
            44,
        )
        for _ in range(1200)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] == -2 for z in out), out[:2])
    Path(".local/twinmid").write_text(repr(out))
