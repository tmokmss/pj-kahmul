import os

from highsave import Path, ThreadPoolExecutor, compact, finish, rows, run

os.environ.pop("HAZARDS", None)
source = finish((26, 29), 6655, 12)


def change(c):
    i, j, k = c
    b = source.copy()
    for n in (10134, 10171):
        b[2 * (n - 26) + 1] = 0
    b[2 * (i - 26) + 1] = 1
    b[2 * (j - 26) + 1] = 2
    for n in range(10172, 10172 + k):
        b[2 * (n - 26)] &= ~8
    return b


def test(c):
    b = change(c)
    r = next(rows(run(b[: 2 * (10250 - 26)], False)))
    if r[16] >= 220:
        z = next(rows(run(b, False)))
        return -int(z[1] == 91), z[2] if z[1] == 91 else -z[2], z[1], r[7], c


if __name__ == "__main__":
    cases = [
        (i, j, k)
        for i in range(10122, 10146)
        for j in range(10149, 10176)
        for k in (0, 14)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:2])
    Path(".local/highboss").write_text(repr(out))
    if out and out[0][0] < 0:
        b = change(out[0][-1])
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("highboss.txt").write_text(compact(b[: 2 * n]))
