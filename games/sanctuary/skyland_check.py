import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product

from run import encode
from skyland import Path, land, rows, run

winner = encode(Path("skyland.txt").read_text())
second = encode(Path("skyheal.txt").read_text())


def candidate(c):
    i, j, k = c
    return land((((((44, 10058, 10103), 10165), 286, 392), i, 14), j, k))


assert candidate((282, 17, 22))[: len(winner)] == winner


def trial(c):
    if isinstance(c, int):
        return [c, *[next(rows(run(b, False, seed=c)))[:8] for b in (winner, second)]]
    b = candidate(c)
    return c, next(rows(run(b, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        samples = list(
            pool.map(trial, product(range(280, 285), range(15, 20), range(20, 25)))
        )
        seeds = list(pool.map(trial, range(147001, 147129)))
    print(
        Counter(x[1] for c, x in samples),
        Counter(x[2] for c, x in samples if x[1] == 91),
    )
    print(Counter((x[1], y[1]) for _, x, y in seeds))
    Path("skyland-check.json").write_text(
        json.dumps({"timing": samples, "seeds": seeds}) + "\n"
    )
