from highburst import Path, ThreadPoolExecutor, compact, finish, rows, run

src = finish((11, 9, 33, 9), 6659, 12)


def change(c):
    i, j, k = c
    b = src.copy()
    for t in range(6659 + i, 6659 + i + j):
        b[2 * t] = (b[2 * t] & ~132) | k
    return b


def test(c):
    b = change(c)
    z = next(rows(run(b, False)))
    return -int(z[1] == 91), z[2] if z[1] == 91 else -z[2], z[1], c


if __name__ == "__main__":
    cases = [
        (i, j, k) for i in range(0, 73, 2) for j in range(2, 44, 4) for k in [4, 0]
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), sum(z[0] < 0 for z in out), out[:2])
    Path(".local/highfall").write_text(repr(out))
    if out[0][0] < 0:
        b = change(out[0][-1])
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("highfall.txt").write_text(compact(b[: 2 * n]))
