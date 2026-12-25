import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product

from preweapon import Path, finish, rows, run
from run import encode

winner = encode(Path("preweapon.txt").read_text())
second = encode(Path("higheyes.txt").read_text())


def candidate(c):
    i, j, k = c
    return finish(((6034, 20, 12, 9, i), j, k), 6659 - i, 12)


assert candidate((74, 6237, 6430)) == winner


def trial(c):
    if isinstance(c, int):
        return [c, *[next(rows(run(b, False, seed=c)))[:8] for b in (winner, second)]]
    b = candidate(c)
    return c, next(rows(run(b, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        samples = list(
            pool.map(
                trial, product(range(72, 77), range(6235, 6240), range(6428, 6433))
            )
        )
        seeds = list(pool.map(trial, range(145001, 145129)))
    print(
        Counter(x[1] for c, x in samples),
        Counter(x[2] for c, x in samples if x[1] == 91),
    )
    print(Counter((x[1], y[1]) for _, x, y in seeds))
    Path("preweapon-check.json").write_text(
        json.dumps({"timing": samples, "seeds": seeds}) + "\n"
    )
