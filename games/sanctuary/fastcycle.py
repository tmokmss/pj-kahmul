from fastfinish import Path, ThreadPoolExecutor, a, compact, random, rows, run, src
from fastpress import seed


def strike(c):
    i, j, k, l = c
    b = src[:12952] + seed[12952:13362]
    for s, n in [(i, j), (k, l)]:
        for t in range(s, s + n):
            if t % 4 == 1:
                b[2 * t] &= 127
    return b


def end(c, t, w):
    b = strike(c)[: 2 * t] + a[13362:]
    if w == 10:
        b[2 * t + 1] = 2
    return b


def test(c):
    b = strike(c)
    r = next((z for z in rows(run(b)) if z[16] == 501), None)
    if not r or r[0] >= 6672:
        return
    z = next(rows(run(end(c, r[0], r[11]), False)))
    if z[1] == 91:
        return z[2], -z[7], r[0], r[11], c


if __name__ == "__main__":
    g = random.Random(779)
    cases = [(0, 0, 0, 0)] + [
        (
            g.randint(6481, 6571),
            g.randint(0, 39),
            g.randint(6574, 6640),
            g.randint(1, 35),
        )
        for _ in range(640)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:2], flush=True)
    Path(".local/fastcycle").write_text(repr(out))
    if out:
        _, _, t, w, c = out[0]
        b = end(c, t, w)
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("fastcycle.txt").write_text(compact(b[: 2 * t]))
