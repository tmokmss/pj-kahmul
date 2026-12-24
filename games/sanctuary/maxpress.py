from maxgate import Path, ThreadPoolExecutor, random, route, rows, run
from run import encode

prefix = route((4963, 4, 5564, 27))


def shoot(c):
    start, n, j, k, d, t = c
    b = bytearray(prefix[: 2 * start] + encode((f"p us q uf{n} ") * 50))
    for x in range(j, j + k):
        b[2 * x] |= 64
    for x in range(j + k + d, j + k + d + t):
        b[2 * x] |= 64
    return b[: 2 * 6740]


def test(c):
    r = next(rows(run(shoot(c), False)))
    return r[15], -r[16], -r[7], r[3] // 512, r[4] // 512, c


if __name__ == "__main__":
    g = random.Random(777)
    cases = [
        (
            g.randint(6550, 6578),
            g.randint(1, 14),
            g.randint(6616, 6642),
            g.randint(1, 20),
            g.randint(1, 10),
            g.randint(3, 30),
        )
        for _ in range(1400)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(out[:4], sum(z[0] == 0 for z in out))
    Path(".local/maxpress").write_text(repr(out))
