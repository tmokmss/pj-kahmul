import random

from shaftjoin import Path, ThreadPoolExecutor, ast, merge, rows, run


def route(c):
    z, i, j, k, l = c
    d = 2906 - z[0]
    b = bytearray(merge(z))
    for t, shift in zip((4785, 4795, 4837, 4890), (i, j, k, l)):
        for n in range(min(t, t + shift), max(t, t + shift)):
            b[2 * (n - d)] ^= 64
    return b


def check(c):
    d = 2906 - c[0][0]
    r = next(rows(run(route(c)[: 2 * (4980 - d)], False)))
    if r[7] > 0 and r[11:13] == [10, 3]:
        return r[3] // 512, -r[7], c


if __name__ == "__main__":
    g = random.Random(111)
    options = [
        z
        for z in ast.literal_eval(Path(".local/shaftdrop").read_text())
        if z[0] <= 2886 and z[1] <= -13
    ]
    cases = [
        (
            g.choice(options),
            g.randint(-8, 4),
            g.randint(-4, 7),
            g.randint(-7, 4),
            g.randint(-8, 5),
        )
        for _ in range(1800)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(check, cases)))
    Path(".local/shaftreturn").write_text(repr(out))
    print(len(out), sum(x[0] <= 890 for x in out), out[:2])
