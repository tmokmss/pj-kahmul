from orbitup import Counter, Path, ThreadPoolExecutor, ast, fire, random, rows, run


def step(c):
    case, t, k, d = c
    b = fire(case)
    for n in range(t, t + k):
        b[2 * n] = (b[2 * n] & ~3) | d
    return b


def test(c):
    r = next(rows(run(step(c)[:21114], False)))
    if r[7]:
        left = [
            int(x.split(",")[3]) - 899
            for x in r[-1].split("|")
            if x.startswith("342,") and x.strip().endswith(",21")
        ]
        return -int(r[16] in (400, 401)), len(left), sum(left), -r[7], r[16], c


if __name__ == "__main__":
    options = ast.literal_eval(Path(".local/orbitup").read_text())[:100]
    g = random.Random(891)
    cases = [
        (
            g.choice(options)[-1],
            g.randint(10345, 10418),
            g.randint(1, 17),
            g.randint(0, 2),
        )
        for _ in range(1500)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), Counter(z[1] for z in out), out[:2])
    Path(".local/orbitside").write_text(repr(out))
