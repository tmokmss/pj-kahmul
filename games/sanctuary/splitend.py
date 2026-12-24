from random import Random

from splitfloor import Path, ThreadPoolExecutor, compact, encode, make, rows, run

keys = make((35, 94, 0))


def build(c):
    i, n, j, d, h, k = c
    return keys[: 2 * i] + encode(f"rf{n} {d}{j} {h}{k} df100 .220")


def test(c):
    r = next(rows(run(build(c), False)))
    return -r[1], r[2] if r[1] == 91 else r[15], -r[7], c, r[0]


if __name__ == "__main__":
    g = Random(817)
    with ThreadPoolExecutor(6) as pool:
        cases = [
            (
                g.randint(11699, 11743),
                g.randint(1, 28),
                g.randint(1, 21),
                g.choice(["rjf", "rf", "lf", "rdf", "ljf"]),
                g.choice(["rjf", "rdf", "rf", "ljf", "df", "uf", "lf"]),
                g.randint(2, 30),
            )
            for _ in range(2000)
        ]
        out = sorted(pool.map(test, cases))
    print(sum(z[0] == -91 for z in out), out[:4])
    Path(".local/splitend").write_text(repr(out))
    if out[0][0] == -91:
        z = out[0]
        b = build(z[3])
        stop = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path(".local/endwin").write_text(compact(b[: 2 * stop]))
