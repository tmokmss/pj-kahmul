import random

from backjoin import Counter, Path, ThreadPoolExecutor, ast, join, rows, run


def fire(c):
    z, t, p, q = c
    b = bytearray(join(z))
    d = 2859 - z[0]
    for i in range(4780, 4810):
        b[2 * (i - d)] = (
            1 | 64 * int(i < t - 7 or i == t - 2 or i >= t) | 128 * int(i % 2 == 0)
        )
    for i in range(p, q):
        b[2 * (i - d)] &= 127
    return b


def test(c):
    r = next(rows(run(fire(c)[: 2 * (4950 - 2859 + c[0][0])], False)))
    if r[7] and r[11] == 10:
        return -r[12], -r[14], r[3] // 512, -r[7], c


if __name__ == "__main__":
    opts = [
        z[-1]
        for z in ast.literal_eval(Path(".local/backjoin").read_text())
        if z[1] > 3800
    ]
    g = random.Random(712)
    cases = [
        (g.choice(opts[:40]), g.randint(4792, 4807), p, p + g.randint(0, 24))
        for p in g.choices(range(4730, 4835), k=1800)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), Counter(x[0] for x in out), out[:2])
    Path(".local/backfire").write_text(repr(out))
