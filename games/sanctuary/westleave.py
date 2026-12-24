import ast
from random import Random

from westhit import Path, ThreadPoolExecutor, build, encode, rows, run

starts = [
    build(z[-1])
    for z in ast.literal_eval(Path(".local/westhit").read_text())
    if z[1] == 0
]


def route(c):
    v, t, m, s = c
    return starts[v][: 2 * t] + encode(f"{m}{s} {m.replace('j', '')}120")


def test(c):
    r = next(rows(run(route(c)[:21786], False)))
    if r[7]:
        return -r[16], -r[7], c, r[3] // 512, r[4] // 512, r[11:15]


if __name__ == "__main__":
    g = Random(910)
    cases = [
        (
            g.randrange(len(starts)),
            g.randint(10774, 10805),
            g.choice(
                ["ljf", "luf", "rjf", "djf", "ldjf", "rujf", "lf", "ujf", "rf", "rdjf"]
            ),
            g.randint(1, 30),
        )
        for _ in range(1500)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] <= -400 for z in out), out[:4])
    Path(".local/westleave").write_text(repr(out))
