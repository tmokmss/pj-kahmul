from fastreserve import Path, ThreadPoolExecutor, compact, random, resume, rows, run

base = resume((6528, 36, 6607, 12), 6648, 12)


def edit(c):
    i, n, j, k = c
    b = base.copy()
    for t, d in [(i, n), (j, k)]:
        for x in range(t, t + d):
            b[2 * x] &= 127
    return b


def test(c):
    b = edit(c)
    r = next(rows(run(b, False)))
    return -int(r[1] == 91), r[2] if r[1] == 91 else -r[2], -r[7], c


if __name__ == "__main__":
    g = random.Random(912)
    cases = [
        (
            g.randint(9460, 9610),
            g.randint(1, 75),
            g.randint(10230, 10442),
            g.randint(1, 68),
        )
        for _ in range(1600)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), sum(z[0] < 0 for z in out), out[:3])
    Path(".local/fastheart").write_text(repr(out))
    if out[0][0] < 0:
        b = edit(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("fastheart.txt").write_text(compact(b[: 2 * t]))
