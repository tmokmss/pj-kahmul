from highfall import Path, ThreadPoolExecutor, compact, rows, run
from highfall import change as fall

src = fall((0, 30, 0))


def change(c):
    i, j, k = c
    b = src.copy()
    b[2 * 10149 + 1] = 0
    b[2 * i + 1] = 2
    for t in range(j, j + k):
        b[t * 2] &= 127
    return b


def test(c):
    b = change(c)
    z = next(rows(run(b, False)))
    return -int(z[1] == 91), z[2] if z[1] == 91 else -z[2], z[1], c


if __name__ == "__main__":
    cases = [
        (i, j, k)
        for i in range(10142, 10158)
        for j in range(10150, 10220, 3)
        for k in (0, 3, 7)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), sum(z[0] < 0 for z in out), out[:2])
    Path(".local/higheyes").write_text(repr(out))
    if out[0][0] < 0:
        b = change(out[0][-1])
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("higheyes.txt").write_text(compact(b[: 2 * n]))
