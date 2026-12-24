from fastpress import a
from fastreturn import Path, ThreadPoolExecutor, back, compact, random, rows, run

src = back((6150, 13, 23, 1))


def strike(c):
    i, j, k, l = c
    b = src[: 2 * 6681]
    for s, n in [(i, j), (k, l)]:
        for t in range(s, s + n):
            if t % 4 == 1:
                b[2 * t] &= 127
            elif t % 4 == 3:
                b[2 * t] |= 128
    return b


def end(c, t, w):
    b = strike(c)[: 2 * t] + a[13362:]
    if w == 10:
        b[2 * t + 1] = 2
    return b


def test(c):
    b = strike(c)
    r = next((z for z in rows(run(b)) if z[16] == 501), None)
    if not r:
        return
    z = next(rows(run(end(c, r[0], r[11]), False)))
    if z[1] == 91:
        return z[2], -z[7], r[0], r[11], c


if __name__ == "__main__":
    g = random.Random(787)
    cases = [(0, 0, 0, 0)] + [
        (
            g.randint(6481, 6571),
            g.randint(0, 24),
            g.randint(6574, 6640),
            g.randint(1, 25),
        )
        for _ in range(720)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:2], flush=True)
    Path(".local/fastfinish").write_text(repr(out))
    _, _, t, w, c = out[0]
    b = end(c, t, w)
    t = next(r[0] for r in rows(run(b)) if r[1] == 91)
    Path("fastfinish.txt").write_text(compact(b[: 2 * t]))
