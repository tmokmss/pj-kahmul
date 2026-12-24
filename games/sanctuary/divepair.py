from ledges import Path, ThreadPoolExecutor, encode, pair, random, rows, run


def dive(c):
    k, s, j, t, m, l = c
    b = pair((642, k, s, t, j, 1))[: 2 * (t + 1)]
    b += encode(f"r{m} lj{l} l100")
    return b[: 2 * 760]


def test(c):
    r = next(rows(run(dive(c), False)))
    if r[12] == 2 and r[13] > 0 and r[4] >= 470 * 512:
        return r[3] // 512, -r[4] // 512, -r[13], c


if __name__ == "__main__":
    g = random.Random(874)
    cases = [
        (
            g.randint(7, 10),
            g.randint(663, 666),
            g.randint(669, 676),
            g.randint(695, 717),
            g.randint(1, 4),
            g.randint(1, 10),
        )
        for _ in range(4400)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:3])
    Path(".local/divepair").write_text(repr(out))
