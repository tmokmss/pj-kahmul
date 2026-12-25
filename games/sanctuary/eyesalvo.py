from firebank import Path, ThreadPoolExecutor, ast, burst, compact, rows, run

z = ast.literal_eval(Path(".local/firebank").read_text())[1][-1][0]


def make(c):
    t, p, w, i, j = c
    b = burst((z, t, p, w))
    for k in range(i, i + j):
        b[k * 2] = (b[k * 2] & ~1) | 2
    return b


def test(c):
    r = next(rows(run(make(c), False)))
    if r[1] == 91:
        return r[2], -r[7], c


if __name__ == "__main__":
    cases = [
        (t, p, w, i, j)
        for t in range(11282, 11312, 2)
        for p, w in ((6, 4), (4, 2), (8, 6), (10, 8), (30, 28), (80, 76))
        for i in range(11293, 11324, 6)
        for j in (0, 6, 12, 18)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(x[0] <= 6964 for x in out), out[:3])
    Path(".local/eyesalvo").write_text(repr(out))
    if out and out[0][0] < 6974:
        b = make(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("eyesalvo.txt").write_text(compact(b[: 2 * t]))
