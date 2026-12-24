import json
from collections import Counter
from itertools import product

from recenter import Path, ThreadPoolExecutor, align, encode, rows, run

winner = encode(Path("recenter.txt").read_text())
alternate = encode(Path("spare.txt").read_text())
assert align((11050, 18, 7, 0))[: len(winner)] == winner


def check(c):
    if isinstance(c, int):
        return [
            c,
            *[next(rows(run(b, False, seed=c)))[:8] for b in [winner, alternate]],
        ]
    return c, next(rows(run(align(c), False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timings = list(
            pool.map(
                check,
                product(range(11048, 11053), range(16, 21), range(5, 10), range(3)),
            )
        )
        seeds = list(pool.map(check, range(141001, 141129)))
    print(
        Counter(r[1] for _, r in timings),
        Counter(r[2] for _, r in timings if r[1] == 91),
    )
    print(Counter((r[1], s[1]) for _, r, s in seeds))
    Path("recenter-check.json").write_text(
        json.dumps({"timings": timings, "seeds": seeds}) + "\n"
    )
