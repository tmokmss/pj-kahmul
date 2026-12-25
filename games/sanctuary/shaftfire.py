from collections import Counter

from shaftreturn import Path, ThreadPoolExecutor, ast, random, route, rows, run


def play(c):
    case, p, q, t, u = c
    d = 2906 - case[0][0]
    b = route(case)
    for n in range(p - d, p + q - d):
        b[2 * n] ^= 128
    for n in range(t - d, 4844 - d):
        b[2 * n] = (b[2 * n] & ~64) | (64 if n != t + u - d else 0)
    return b


def check(c):
    d = 2906 - c[0][0][0]
    r = next(rows(run(play(c)[: 2 * (4980 - d)], False)))
    return -int(r[7] > 0 and r[11:13] == [10, 3]), r[3] // 512, -r[7], c


if __name__ == "__main__":
    g = random.Random(985)
    options = [
        z
        for z in ast.literal_eval(Path(".local/shaftdrop").read_text())
        if z[0] <= 2886 and z[1] <= -13
    ]
    cases = [
        (
            (g.choice(options), 0, 0, 0, g.randint(-8, 5)),
            g.randint(4670, 4830),
            g.randint(1, 50),
            g.randint(4812, 4838),
            g.randint(1, 9),
        )
        for _ in range(2800)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(check, cases))
    Path(".local/shaftfire").write_text(repr(out))
    print(
        Counter(x[0] for x in out), sum(x[0] < 0 and x[1] <= 890 for x in out), out[:2]
    )
