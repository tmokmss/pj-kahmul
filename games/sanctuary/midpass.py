from twinmid import Path, ThreadPoolExecutor, build, encode, random, rows, run

prefix = build((5334, 36, 1, 2, 8, 44))[: 2 * 5405]
for i in range(5021, 5098):
    prefix[2 * i] &= 127
prefix += encode("lq l56 lj9 l lj30")


def route(c):
    i, j, k, h, n, u = c
    return prefix[: 2 * i] + encode(f"l{j} uj{k} l lj{h} l{n} uj{u} l lj48 l100")


def test(c):
    b = route(c)
    r = next(rows(run(b[: 2 * 5720], False)))
    if r[7] and r[3] < 672 * 512:
        return r[3] // 512, -r[7], r[4] // 512, c


if __name__ == "__main__":
    g = random.Random(619)
    cases = [
        (
            g.randint(5496, 5500),
            g.randint(1, 30),
            g.randint(4, 26),
            g.randint(6, 31),
            g.randint(6, 88),
            g.randint(5, 29),
        )
        for _ in range(1500)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:2])
    Path(".local/midpass").write_text(repr(out))
