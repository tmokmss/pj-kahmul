import re
from random import Random

from thirdburst import Path, ThreadPoolExecutor, base, encode, rows, run


def build(c):
    i, j, n, t, h = c
    return base[: 2 * i] + encode(f"df{j} djf{n} df{t} djf{h} df60")


def test(c):
    r = next(rows(run(build(c)[:8180], False)))
    return int(re.search(r"322,1584,200,(\d+)", r[-1])[1]), c


if __name__ == "__main__":
    g = Random(717)
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            pool.map(
                test,
                [
                    (
                        g.randint(4040, 4056),
                        g.randint(1, 17),
                        g.randint(1, 14),
                        g.randint(1, 16),
                        g.randint(1, 11),
                    )
                    for _ in range(1800)
                ],
            )
        )
    print(sum(z[0] <= 968 for z in out), out[:5])
    Path(".local/thirdjump").write_text(repr(out))
