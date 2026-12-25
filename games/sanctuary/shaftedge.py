from shaftfire import Path, ThreadPoolExecutor, ast, play, rows, run


def launch(c):
    case, t = c
    d = 2906 - case[0][0][0]
    b = play(case)
    for n in range(4810, 4860):
        b[2 * (n - d)] = (b[2 * (n - d)] & ~64) | (
            64 if n < t - 5 or n == t or n >= t + 2 else 0
        )
    return b


def test(c):
    d = 2906 - c[0][0][0][0]
    r = next(rows(run(launch(c)[: 2 * (4980 - d)], False)))
    return -int(r[7] > 0 and r[11:13] == [10, 3]), r[3] // 512, -r[7], c


if __name__ == "__main__":
    options = ast.literal_eval(Path(".local/shaftfire").read_text())[:100]
    cases = [(z[-1], t) for z in options for t in range(4826, 4858)]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    Path(".local/shaftedge").write_text(repr(out))
    print(
        sum(x[0] < 0 for x in out), sum(x[0] < 0 and x[1] <= 890 for x in out), out[:2]
    )
