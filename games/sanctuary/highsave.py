from highalign import Path, ThreadPoolExecutor, a, ast, build, rows, run
from select_run import compact

base = build(ast.literal_eval(Path(".local/highalign").read_text())[0][-1])


def adjust(c):
    b = base[: 2 * (6750 - 29)]
    for i in c:
        t = 6521 - 29 + 4 * i
        b[t * 2 + 1] = b[t * 2 + 5] = 0
    return b


def finish(c, t, w):
    b = adjust(c)[: 2 * t] + a[2 * 6681 :]
    if w == 10:
        b[2 * t + 1] = 2
    return b


def test(c):
    b = adjust(c)
    r = next((r for r in rows(run(b)) if r[16] == 501), None)
    if r:
        t, w = r[0], r[11]
        z = next(rows(run(finish(c, t, w), False)))
        return -int(z[1] == 91), z[2] if z[1] == 91 else -z[2], z[1], t, w, c


if __name__ == "__main__":
    import itertools

    print([r[0] for r in rows(run(a[:13450])) if r[16] == 501][:1], flush=True)
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, itertools.combinations(range(39), 2))))
    from collections import Counter

    print(Counter(z[2] for z in out), out[:2])
    Path(".local/highsave").write_text(repr(out))
    if out and out[0][0] < 0:
        t, w, c = out[0][-3:]
        b = finish(c, t, w)
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("highsave.txt").write_text(compact(b[: 2 * n]))
