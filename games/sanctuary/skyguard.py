from skysync import Path, ThreadPoolExecutor, ast, compact, fire, random, rows, run

choices = [
    z[-1] for z in ast.literal_eval(Path(".local/skysync").read_text()) if z[0] == 0
]


def change(c):
    s, i, j = c
    b = fire(s)
    t = s[0][1] + i
    for n in range(t, t + j):
        b[n * 2] &= 127
    return b


def test(c):
    b = change(c)
    t = c[0][0][1]
    r = next(rows(run(b[: 2 * (t + 564)], False)))
    if r[16] >= 400 and r[7]:
        z = next(rows(run(b, False)))
        return -int(z[1] == 91), z[2] if z[1] == 91 else -z[2], -r[7], c


if __name__ == "__main__":
    g = random.Random(9873)
    cases = [
        (g.choice(choices), g.randint(252, 394), g.randint(2, 23)) for _ in range(1260)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(out),
        sum(z[0] < 0 for z in out),
        min((z[2] for z in out), default=0),
        out[:2],
    )
    Path(".local/skyguard").write_text(repr(out))
    if out and out[0][0] < 0:
        b = change(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("skyguard.txt").write_text(compact(b[: 2 * t]))
