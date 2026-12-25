from orbitjump import (
    Counter,
    Path,
    ThreadPoolExecutor,
    compact,
    direct,
    random,
    rows,
    run,
)
from run import encode


def mix(c):
    k, p, q, h, w, d, t = c
    b = direct(((1, 0, 0, 11176, 1), 11198, 11248))[: 2 * 11190] + encode("rf176 .250")
    for i in range(11190, 11257):
        b[2 * i] = (2 if i >= k else 0) | (128 if (i + d) % 2 == 0 else 0)
    for i in range(p, q, h):
        b[2 * i + 1] = 1
        b[2 * (i + w) + 1] = 2
    for i in range(t, t + 10):
        b[2 * i] &= ~2
    return b


def test(c):
    r = next(rows(run(mix(c), False)))
    return -int(r[1] == 91), r[2] if r[1] == 91 else r[15], -r[7], r[16], c


if __name__ == "__main__":
    g = random.Random(812)
    cases = []
    for _ in range(2100):
        h = g.choice((4, 6, 8, 10))
        cases.append(
            (
                g.randint(11190, 11204),
                g.randint(11190, 11205),
                g.randint(11243, 11259),
                h,
                g.randint(2, h - 1),
                g.randrange(2),
                g.randint(11205, 11261),
            )
        )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter(z[3] for z in out), out[:2])
    Path(".local/orbitmix").write_text(repr(out))
    if out[0][0] < 0:
        b = mix(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("orbitmix.txt").write_text(compact(b[: 2 * t]))
