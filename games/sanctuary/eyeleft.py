from eyeoffset import Path, ThreadPoolExecutor, compact, json, product, rows, run, shift


def move(c):
    n, at, d = c
    return shift((n, d, at - 2077))


def test(c):
    v = move(c)
    p = next(rows(run(v[: 2 * (11604 + 2268 - c[2])], False)))
    if p[7] <= 0:
        return
    score = sum(
        max(0, int(x.split(",")[3]) - 899)
        for x in p[-1].split("|")
        if x.startswith("342,")
    )
    q = next(rows(run(v, False)))[:3] if p[16] >= 400 or score == 0 else None
    return [score, c, p[:17], q]


if __name__ == "__main__":
    cases = [
        (l, i, d)
        for l, i, d in product(
            [1, 5, 8, 11, 13, 15, 16, 18, 20], range(2056, 2078), range(1, 15)
        )
        if d <= l + 1 and i - d >= 2050
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:3])
    Path("eyeleft-search.json").write_text(json.dumps(out) + "\n")
    wins = sorted((q[2], c) for _, c, _, q in out if q and q[1] == 91)
    print(wins[:3])
    if wins:
        Path("eyeleft.txt").write_text(compact(move(wins[0][1])))
