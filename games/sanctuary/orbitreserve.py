from orbitside import Counter, Path, ThreadPoolExecutor, ast, random, rows, run, step

options = [
    z[-1] for z in ast.literal_eval(Path(".local/orbitside").read_text()) if z[1] == 0
]


def save(c):
    idx, p, q, t, n = c
    b = step(options[idx])
    for i in range(10304, 10455):
        b[2 * i + 1] = 0
    b[2 * p + 1] = 1
    b[2 * q + 1] = 2
    for i in range(t, t + n):
        b[2 * i] &= 127
    return b


def test(c):
    b = save(c)
    b[21122 + 1] = 1
    r = next(rows(run(b[:21124], False)))
    if r[7] and r[16] in (400, 401):
        return -r[14], -r[7], -r[12], r[3] // 512, r[4] // 512, c


if __name__ == "__main__":
    g = random.Random(1893)
    cases = [
        (i, options[i][0][0][4], q, 10370, 0)
        for i in range(len(options))
        for q in range(10355, 10456)
        if q > options[i][0][0][4]
    ]
    cases += [
        (
            g.randrange(len(options)),
            g.randint(10330, 10359),
            g.randint(10360, 10435),
            g.randint(10355, 10439),
            g.randint(1, 19),
        )
        for _ in range(1800)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter((x[0], x[2]) for x in out), out[:2])
    Path(".local/orbitreserve").write_text(repr(out))
