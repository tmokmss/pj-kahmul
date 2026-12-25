from ast import literal_eval

from prereturn import Path, ThreadPoolExecutor, a, compact, random, route, rows, run

choices = [
    z[-1] for z in literal_eval(Path(".local/prereturn").read_text()) if z[3] <= -35
]


def change(c):
    s, i, j = c
    b = route(s)
    if i:
        b[2 * (i - s[-1]) + 1] = 2
        b[2 * (j - s[-1]) + 1] = 1
    return b


def finish(c, t, w):
    b = change(c)[: 2 * t] + a[2 * 6659 :]
    if w == 10:
        b[2 * t + 1] = 2
    return b


def test(c):
    b = change(c)
    d = c[0][-1]
    r = next(rows(run(b[: 2 * (6495 - d)], False)))
    if r[7] >= 35 and r[11:13] == [12, 1] and r[3] <= 180 * 512:
        q = next((q for q in rows(run(b[: 2 * (6700 - d)])) if q[16] == 501), None)
        if q and q[2] < 4332:
            z = next(rows(run(finish(c, q[0], q[11]), False)))
            return (
                -int(z[1] == 91),
                z[2] if z[1] == 91 else -z[2],
                z[1],
                q[2],
                -q[7],
                q[0],
                q[11],
                c,
            )


if __name__ == "__main__":
    g = random.Random(4371)
    cases = [(s, 0, 0) for s in choices] + [
        (g.choice(choices), g.randint(6160, 6350), g.randint(6360, 6480))
        for _ in range(1100)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(z[2] == 87 for z in out), out[:2])
    Path(".local/preweapon").write_text(repr(out))
    if out and out[0][0] < 0:
        t, w, c = out[0][-3:]
        b = finish(c, t, w)
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("preweapon.txt").write_text(compact(b[: 2 * n]))
