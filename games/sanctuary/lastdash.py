from openfinish import Path, ThreadPoolExecutor, ast, compact, finish, rows, run

best = ast.literal_eval(Path(".local/openfinish").read_text())[0][-1]


def dash(c):
    i, j, k, l = c
    b = finish((best[0], 11346 + l, 6))
    b[2 * 11250 + 1] = 0
    b[2 * (11250 + i) + 1] = 1
    for t in range(11255 + j, 11255 + j + k):
        b[2 * t] = (b[2 * t] & ~1) | 2
    return b


def trial(c):
    r = next(rows(run(dash(c), False)))
    if r[1] == 91:
        return r[2], -r[7], c


if __name__ == "__main__":
    cases = [
        (i, j, k, l)
        for i in range(-6, 11, 2)
        for j in range(-9, 3, 2)
        for k in (6, 12, 18, 24)
        for l in (-4, 0, 4, 8, 12)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(trial, cases)))
    print(len(cases), len(out), sum(x[0] < 6920 for x in out), out[:3])
    Path(".local/lastdash").write_text(repr(out))
    if out and out[0][0] < 6924:
        b = dash(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("lastdash.txt").write_text(compact(b[: 2 * t]))
