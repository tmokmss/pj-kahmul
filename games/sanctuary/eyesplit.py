import re
from random import Random

from shiftboss import Path, ThreadPoolExecutor, encode, rows, run

starts = [
    encode(Path(".local/shifteyes" + str(i)).read_text()) for i in (11, 12, 13, 14, 15)
]


def build(c):
    i, s = c
    return starts[i] + encode(s)


def test(c):
    b = build(c)
    r = next(rows(run(b[:21884], False)))
    if not r[7]:
        return
    eyes = [int(x) for x in re.findall(r"\|342,-?\d+,-?\d+,(\d+),21", r[-1])]
    return (
        -r[16],
        sum(max(0, x - 899) for x in eyes),
        -r[7],
        c,
        r[3] // 512,
        r[4] // 512,
    )


if __name__ == "__main__":
    g = Random(818)
    cases = [
        (
            g.randrange(5),
            " ".join(
                g.choice(
                    [
                        "rdf",
                        "df",
                        "rjf",
                        "rf",
                        "djq",
                        "djf",
                        "rdjf",
                        "lf",
                        "ruf",
                        "df",
                        "dp",
                        "lf",
                        "rdj",
                    ]
                )
                + str(g.randint(1, 22))
                for _ in range(6)
            )
            + " rdf120",
        )
        for _ in range(1800)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] <= -400 for z in out), out[:4])
    Path(".local/eyesplit").write_text(repr(out))
