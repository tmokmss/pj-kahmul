import ast

from firstgate import Path, ThreadPoolExecutor, build, encode, rows, run

starts = [
    z[-1]
    for z in ast.literal_eval(Path(".local/firstgate12").read_text())
    if z[0] == -2
]


def pair(c):
    v, i, n = c
    return build(starts[v])[: 2 * i] + encode(
        "rf" + str(n) + " dq " + "dj d djs d5 " * 16
    )


def test(c):
    r = next(rows(run(pair(c)[:7680], False)))
    if "322,1648,56,968,2" in r[-1]:
        return (
            next(z.strip() for z in r[-1].split("|") if z.startswith("322,1792")),
            r[3] // 512,
            r[7],
            c,
        )


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            filter(
                None,
                pool.map(
                    test,
                    [
                        (v, i, n)
                        for v in range(len(starts))
                        for i in range(3718, 3732)
                        for n in range(1, 16)
                    ],
                ),
            )
        )
    print(len(out), sum("968,2" in z[0] for z in out), out[-5:])
    Path(".local/firstpair").write_text(repr(out))
