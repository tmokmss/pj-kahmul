from orbitrush import Counter, Path, ThreadPoolExecutor, compact, rows, run, rush
from run import encode


def fight(c):
    t, p, q, i = c
    b = rush((1, t, p, q))
    b = b[: 2 * q + 2] + encode("rf160 .250")
    for n in range(11108 + i, 11132):
        b[2 * n] &= ~1
    return b


def test(c):
    r = next(rows(run(fight(c), False)))
    return -int(r[1] == 91), r[2] if r[1] == 91 else r[15], -r[7], r[16], c


if __name__ == "__main__":
    cases = [
        (t, p, q, i)
        for i in (18, 21, 24)
        for t in range(11171, 11182)
        for p in range(11188, 11204, 2)
        for q in range(11244, 11258, 2)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter(z[3] for z in out), out[:2])
    Path(".local/orbitclose").write_text(repr(out))
    if out[0][0] < 0 and out[0][1] < 6893:
        b = fight(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("orbitclose.txt").write_text(compact(b[: 2 * t]))
