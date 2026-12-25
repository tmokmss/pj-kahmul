import ast

from stonefront import Path, ThreadPoolExecutor, base, encode, random, rows, run, start


def route(c):
    case, k, m, h, u = c
    n = 1726 + sum(case) + 5
    return (
        start(case)[: 2 * n] + encode(f"rjf{k} rf{m} rj r rjf{h} rf{u}") + base[3926:]
    )


def test(c):
    b = route(c)
    d = (len(base) - len(b)) // 2
    r = next(rows(run(b[: 2 * (2197 - d)], False)))
    if r[7] >= 45 and r[3] >= 1240 * 512:
        return -d, -r[7], r[3] // 512, r[4] // 512, c


if __name__ == "__main__":
    options = ast.literal_eval(Path(".local/stonefront").read_text())[:130]
    g = random.Random(912)
    cases = [
        (
            g.choice(options)[-1],
            g.randint(44, 50),
            g.randint(7, 12),
            g.randint(17, 45),
            g.randint(7, 13),
        )
        for _ in range(3500)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] < 0 for z in out), out[:2])
    Path(".local/stoneland").write_text(repr(out))
