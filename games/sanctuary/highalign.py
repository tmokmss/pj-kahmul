from highnext import Path, ThreadPoolExecutor, ast, move, random, rows, run
from midlane import a

starts = [
    z[-1] for z in ast.literal_eval(Path(".local/highnext").read_text()) if z[0] == -2
]


def build(c):
    spec, t, d = c
    b = move(spec)[: 2 * t] + a[2 * (t + d) :]
    b[2 * t + 1] = 1
    return b


def test(c):
    b = build(c)
    r = next(rows(run(b[: 2 * (5330 - c[-1])], False)))
    if r[7] and r[3] < 900 * 512:
        z = next(rows(run(b, False)))
        return (
            -int(z[1] == 91),
            z[2] if z[1] == 91 else -z[2],
            z[1],
            -r[7],
            r[3] // 512,
            c,
        )


if __name__ == "__main__":
    g = random.Random(573)
    cases = [
        (g.choice(starts), g.randint(3857, 3891), g.randint(23, 46))
        for _ in range(1700)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:2])
    Path(".local/highalign").write_text(repr(out))
