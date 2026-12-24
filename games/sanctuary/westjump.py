from random import Random

from lastturn import a, compact
from westescape import Path, ThreadPoolExecutor, build, encode, rows, run

start = (build((28, 10870, 21, "r", "l", 6))[:21990] + encode("lp l122 .300"))[
    :22570
] + a[22672:]


def route(c):
    i, n, d, m, j, h = c
    return start[: 2 * i] + encode(f"rjf{n} {d}{m} ljf{j} {h}145 .220")


def test(c):
    r = next(rows(run(route(c), False)))
    return -r[1], r[2] if r[1] == 91 else r[15], -r[7], c, r[0]


if __name__ == "__main__":
    g = Random(628)
    cases = [
        (
            g.randint(11581, 11608),
            g.randint(2, 22),
            g.choice(["rf", "rdf", "ruf", "df"]),
            g.randint(7, 37),
            g.randint(1, 14),
            g.choice(["uf", "f", "df", "rf", "lf", "ruf"]),
        )
        for _ in range(2000)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(sum(z[0] == -91 for z in out), out[:4])
    Path(".local/westjump").write_text(repr(out))
    if out[0][0] == -91:
        b = route(out[0][3])
        stop = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path(".local/westwin").write_text(compact(b[: 2 * stop]))
