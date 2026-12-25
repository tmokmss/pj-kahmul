import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product

from risefree import Path, route, rows, run
from run import encode

winner = encode(Path("risefree.txt").read_text())
second = encode(Path("rocklink.txt").read_text())


def candidate(c):
    i, j, k = c
    return route((i, 2, j, k))


assert candidate((2, 28, 7))[: len(winner)] == winner


def trial(c):
    if isinstance(c, int):
        return [c, *[next(rows(run(b, False, seed=c)))[:8] for b in (winner, second)]]
    b = candidate(c)
    return c, next(rows(run(b, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        samples = list(
            pool.map(trial, product(range(1, 6), range(26, 31), range(5, 10)))
        )
        seeds = list(pool.map(trial, range(149001, 149129)))
    print(
        Counter(x[1] for c, x in samples),
        Counter(x[2] for c, x in samples if x[1] == 91),
    )
    print(Counter((x[1], y[1]) for _, x, y in seeds))
    Path("risefree-check.json").write_text(
        json.dumps({"timing": samples, "seeds": seeds}) + "\n"
    )
