import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product

from run import encode
from skyheal import Path, alter, rows, run

winner = encode(Path("skyheal.txt").read_text())
second = encode(Path("preweapon.txt").read_text())


def candidate(c):
    i, j, k = c
    return alter((((10077, 10124), i, 10571), j, k))


assert candidate((10489, 10487, 7))[: len(winner)] == winner


def trial(c):
    if isinstance(c, int):
        return [c, *[next(rows(run(b, False, seed=c)))[:8] for b in (winner, second)]]
    b = candidate(c)
    return c, next(rows(run(b, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        samples = list(
            pool.map(
                trial, product(range(10487, 10492), range(10485, 10490), range(5, 10))
            )
        )
        seeds = list(pool.map(trial, range(146001, 146129)))
    print(
        Counter(x[1] for c, x in samples),
        Counter(x[2] for c, x in samples if x[1] == 91),
    )
    print(Counter((x[1], y[1]) for _, x, y in seeds))
    Path("skyheal-check.json").write_text(
        json.dumps({"timing": samples, "seeds": seeds}) + "\n"
    )
