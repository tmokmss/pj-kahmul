import ast
from random import Random

from westflat import Path, ThreadPoolExecutor, encode, make, rows, run

sources = [
    make(z[3])
    for z in ast.literal_eval(Path(".local/westflat").read_text())
    if z[0] == -401
]


def build(c):
    i, t, n, d, j, m = c
    return sources[i][: 2 * t] + encode(f"{d}jf{n} {d or '.'} {j}jf{m} rf180")


def test(c):
    r = next(rows(run(build(c)[:21990], False)))
    if r[7] and r[16] in (410, 411):
        return -r[7], c, r[3] // 512, r[4] // 512, r[11:15]


if __name__ == "__main__":
    g = Random(710)
    cases = [
        (
            g.randrange(len(sources)),
            g.randint(10823, 10891),
            g.randint(1, 22),
            g.choice(["r", "l", "u", ""]),
            g.choice(["r", "l", "u", ""]),
            g.randint(1, 48),
        )
        for _ in range(1920)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:5])
    Path(".local/westescape").write_text(repr(out))
