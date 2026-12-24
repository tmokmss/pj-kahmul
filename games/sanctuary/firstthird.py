from random import Random

from firstgate import src
from firstpair import Path, ThreadPoolExecutor, ast, pair, rows, run

choices = [
    z[-1]
    for z in ast.literal_eval(Path(".local/firstpair").read_text())
    if "968,2" in z[0]
]


def join(c):
    a, n = c
    return pair(a)[: 2 * (3858 - n)] + src[2 * 3858 :]


def test(c):
    n = c[1]
    r = next(rows(run(join(c)[: 2 * (4159 - n)], False)))
    if r[7] and "322,1584,200,968,2" in r[-1] and "322,1792" not in r[-1]:
        return -n, -r[7], c, r[3] // 512, r[4] // 512


if __name__ == "__main__":
    g = Random(719)
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            filter(
                None,
                pool.map(
                    test, [(g.choice(choices), g.randint(25, 55)) for _ in range(1600)]
                ),
            )
        )
    print(len(out), out[:4])
    Path(".local/firstthird").write_text(repr(out))
