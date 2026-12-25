import os
import random

from highsave import Path, ThreadPoolExecutor, a, base, compact, rows, run

os.environ.pop("HAZARDS", None)


def strike(c):
    b = base[: 2 * 6665]
    for i, n in zip(c[::2], c[1::2]):
        for j in range(i, min(40, i + n)):
            b[2 * (6526 - 29 + j * 4)] &= 127
    return b


def finish(c, t, w):
    b = strike(c)[: 2 * t] + a[2 * 6681 :]
    if w == 10:
        b[2 * t + 1] = 2
    return b


def test(c):
    b = strike(c)
    z = next(rows(run(b[:13326], False)))
    if z[16] != 501:
        return
    r = next(r for r in rows(run(b)) if r[16] == 501)
    t, w = r[0], r[11]
    b = finish(c, t, w)
    q = next(rows(run(b[: 2 * (t + 10135 - 6681)], False)))
    if q[14] < 7:
        return
    z = next(rows(run(b, False)))
    return -int(z[1] == 91), z[2] if z[1] == 91 else -z[2], z[1], -q[14], t, w, c


if __name__ == "__main__":
    g = random.Random(309)
    cases = sorted(
        {
            (g.randrange(22), g.randint(2, 13), g.randrange(21, 39), g.randint(2, 13))
            for _ in range(1560)
        }
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/highburst").write_text(repr(out))
    if out and out[0][0] < 0:
        t, w, c = out[0][-3:]
        b = finish(c, t, w)
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("highburst.txt").write_text(compact(b[: 2 * n]))
