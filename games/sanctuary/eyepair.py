import random

from eyefinish import Path, ThreadPoolExecutor, compact, finish, rows, run


def pair(c):
    p, q, t, h, k, s, d = c
    b = finish((p, q, 11143, 110, 1))
    for i in range(t, 11237):
        b[2 * i] = (1 if (i - t + s) % h < k else d) | (b[2 * i] & 128)
    return b


def test(c):
    r = next(rows(run(pair(c), False)))
    if r[1] == 91:
        return r[2], -r[7], c


if __name__ == "__main__":
    g = random.Random(416)
    cases = []
    for _ in range(1700):
        h = g.choice([2, 4, 4, 6, 8])
        cases.append(
            (
                g.choice([11132, 11136, 11140, 11142]),
                g.randrange(11160, 11180, 2),
                g.randint(11143, 11188),
                h,
                g.randrange(1, h),
                g.randrange(h),
                g.choice([0, 2, 2]),
            )
        )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(x[0] < 6800 for x in out), out[:2])
    Path(".local/eyepair").write_text(repr(out))
    if out and out[0][0] < 6820:
        b = pair(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("eyepair.txt").write_text(compact(b[: 2 * t]))
