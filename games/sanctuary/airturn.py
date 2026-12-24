from ledges import Path, ThreadPoolExecutor, encode, pair, random, rows, run


def air(c):
    s, j, t, m, l = c
    b = pair((642, 8, s, t, j, 1))[: 2 * (t - m)]
    if m:
        b += encode(f"l{m}")
    b += encode(f"rf lj{l} l100")
    return b[: 2 * 740]


def test(c):
    r = next(rows(run(air(c), False)))
    if r[12] == 2 and r[13] > 0 and r[4] >= 470 * 512:
        return r[3] // 512, -r[4] // 512, -r[13], c


if __name__ == "__main__":
    g = random.Random(487)
    cases = [
        (
            g.randint(663, 666),
            g.randint(669, 676),
            g.randint(694, 713),
            g.randint(0, 11),
            g.randint(1, 7),
        )
        for _ in range(4000)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:3])
    Path(".local/airturn").write_text(repr(out))
