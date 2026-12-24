from random import Random

from shiftboss import Path, ThreadPoolExecutor, encode, rows, run, shift


def build(c):
    i, s, t, h, d, j, k = c
    a = shift(i)
    b = encode(f"ruf{t - s} p {d}{h - t - 1} q djf{j} rdf{k} df100")
    return a[: 2 * s] + b[: 2 * (10371 - s)] + a[20742:]


def test(c):
    r = next(rows(run(build(c)[:20744], False)))
    return (0 if r[16] == 222 else r[15]), r[16], -r[7], c


if __name__ == "__main__":
    g = Random(331)
    cases = [
        (
            g.choice([-58, -57, -8, -3, 0, 5, 6, 7]),
            g.randint(10239, 10253),
            g.randint(10254, 10269),
            g.randint(10284, 10303),
            g.choice(["ruf", "rf", "rdf"]),
            g.randint(9, 20),
            g.randint(7, 20),
        )
        for _ in range(3072)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(sum(z[1] == 222 for z in out), out[:5])
    Path(".local/shiftaim").write_text(repr(out))
