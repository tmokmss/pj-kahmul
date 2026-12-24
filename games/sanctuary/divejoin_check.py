import json
from collections import Counter
from itertools import product

from divejoin import Path, ThreadPoolExecutor, encode, join, rows, run

winner = encode(Path("divejoin.txt").read_text())
assert join(((8, 664, 672, 711, 4, 3), 5)) == winner


def check(c):
    if isinstance(c, int):
        r = next(rows(run(winner, False, seed=c)))
        shaft = next(rows(run(winner[:2248], False, seed=c)))
        return c, r[:8], shaft[11:15]
    b = join(((8, 664, 672, *c), 5))
    return c, next(rows(run(b, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timings = list(
            pool.map(check, product(range(709, 714), range(2, 7), range(1, 6)))
        )
        seeds = list(pool.map(check, range(142001, 142129)))
    print(
        Counter(r[1] for _, r in timings),
        Counter(r[2] for _, r in timings if r[1] == 91),
    )
    print(
        Counter(r[1] for _, r, _ in seeds), Counter(tuple(w[:3]) for _, _, w in seeds)
    )
    Path("divejoin-check.json").write_text(
        json.dumps({"timings": timings, "seeds": seeds}) + "\n"
    )
