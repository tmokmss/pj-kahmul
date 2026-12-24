import random

from fastpress import Path, ThreadPoolExecutor, a, compact, rows, run, seed


def change(c):
    i, j, k, l = c
    b = seed[: 2 * 6682]
    for s, n in [(i, j), (k, l)]:
        for x in range(s, s + n):
            if x % 4 == 1:
                b[2 * x] &= 127
    return b


def resume(c, t, w):
    b = change(c)[: 2 * t] + a[2 * 6681 :]
    if w == 10:
        b[2 * t + 1] = 2
    return b


def test(c):
    b = change(c)
    raw = run(b)
    if " 0 501 " not in raw:
        return
    r = next((x for x in rows(raw) if x[16] == 501), None)
    if r is None or r[2] >= 4354:
        return
    q = next(rows(run(resume(c, r[0], r[11]), False)))
    return -int(q[1] == 91), q[2] if q[1] == 91 else -q[2], q[1], r[0], r[11], c


if __name__ == "__main__":
    g = random.Random(639)
    cases = [
        (
            g.randint(6480, 6585),
            g.randint(9, 39),
            g.randint(6586, 6636),
            g.randint(4, 24),
        )
        for _ in range(1100)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    from collections import Counter

    print(Counter(z[2] for z in out), out[:2])
    Path(".local/fastreserve").write_text(repr(out))
    if out and out[0][0] < 0:
        t, w, c = out[0][-3:]
        b = resume(c, t, w)
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("fastreserve.txt").write_text(compact(b[: 2 * t]))
