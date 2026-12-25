import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product

from higheyes import Path, change, rows, run
from run import encode

winner = encode(Path("higheyes.txt").read_text())
second = encode(Path("earlyturn.txt").read_text())
assert change((10145, 10168, 3))[: len(winner)] == winner


def trial(c):
    if isinstance(c, int):
        return [c, *[next(rows(run(b, False, seed=c)))[:8] for b in (winner, second)]]
    b = change(c)
    return c, next(rows(run(b, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        samples = list(
            pool.map(
                trial, product(range(10143, 10148), range(10166, 10171), range(1, 6))
            )
        )
        seeds = list(pool.map(trial, range(144001, 144129)))
    print(
        Counter(x[1] for c, x in samples),
        Counter(x[2] for c, x in samples if x[1] == 91),
    )
    print(Counter((x[1], y[1]) for _, x, y in seeds))
    Path("higheyes-check.json").write_text(
        json.dumps({"timing": samples, "seeds": seeds}) + "\n"
    )
