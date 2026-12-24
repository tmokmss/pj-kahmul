from shaft import build, encode
from twinxp import Path, ThreadPoolExecutor, line, random, rows, run


def pair(c):
    start, k, s, t, j, m = c
    return line((start, k, s, 700, 666, 13))[: 2 * j] + encode(f"r{t - j} rf r{m} l75")


def test(c):
    b = pair(c)
    r = next(rows(run(b, False)))
    return -r[12], -r[13], len(b) // 2 - r[4] / 1536, r[3] // 512, r[4] // 512, c


if __name__ == "__main__":
    g = random.Random(992)
    cases = [
        (
            642,
            g.randint(7, 10),
            g.randint(662, 666),
            g.randint(699, 724),
            g.randint(668, 679),
            g.randint(1, 10),
        )
        for _ in range(2600)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(out[:4])
    Path(".local/ledges").write_text(repr(out))


def full():
    from shaft import a

    b = pair((642, 8, 665, 704, 672, 3))
    suffix = build((804, 30, 4, 853, 27)) + encode("rp") + a[2126:]
    suffix[1643] = 0
    return b + suffix[2 * 716 :]
