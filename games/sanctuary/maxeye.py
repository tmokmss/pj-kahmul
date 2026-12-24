from maxexit import Path, ThreadPoolExecutor, ball, rows, run

b = ball()


def fire(c):
    i, j, m = c
    z = b.copy()
    if not m:
        z[2 * 10191 + 1] = z[2 * 10228 + 1] = 0
    for x in range(i, i + j):
        z[2 * x] &= 127
    return z


def test(c):
    r = next(rows(run(fire(c)[: 2 * 10552], False)))
    return (
        abs(r[17] // 512 - 370) + abs(r[4] // 512 - 178) + abs(r[16] - 311),
        -r[7],
        r[16],
        c,
    )


if __name__ == "__main__":
    cases = [
        (i, j, m)
        for i in range(10103, 10240, 4)
        for j in range(1, 42, 3)
        for m in (0, 1)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(out[:4], sum(z[0] == 0 for z in out))
    Path(".local/maxeye").write_text(repr(out))
