from random import Random

from combat import foe
from westleave import Path, ThreadPoolExecutor, encode, rows, run, starts


def make(c):
    i, t, n, d, h, j = c
    return starts[i][: 2 * t] + encode(f"lf{n} {d}{h} {j}120")


def test(c):
    r = next(rows(run(make(c)[:21786], False)))
    if r[7]:
        return -r[16], sum(max(0, z[3] - 899) for z in foe(r, 3)), -r[7], c, r[3] // 512


if __name__ == "__main__":
    g = Random(612)
    cases = [
        (
            g.randrange(5),
            g.randint(10781, 10792),
            g.randint(1, 16),
            g.choice(["uf", "rf", "f", "lf", "d", "u", "l", "q"]),
            g.randint(1, 24),
            g.choice(["uf", "lf", "rf", "f", "df"]),
        )
        for _ in range(1500)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] <= -400 for z in out), out[:4])
    Path(".local/westflat").write_text(repr(out))
