import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product

from earlyturn import Path, route, rows, run
from run import encode

winner = encode(Path("earlyturn.txt").read_text())
second = encode(Path("fastfinish.txt").read_text())
assert route(6670) == winner


def trial(c):
    if isinstance(c, int):
        return [c, *[next(rows(run(b, False, seed=c)))[:8] for b in (winner, second)]]
    i, j, k = c
    b = route(i)
    b[2 * 6150 : 2 * 6267] = encode(f"rf{j} lf{k} uf{117 - j - k}")
    return c, next(rows(run(b, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        samples = list(
            pool.map(trial, product(range(6668, 6673), range(11, 16), range(21, 26)))
        )
        seeds = list(pool.map(trial, range(143001, 143129)))
    print(
        Counter(x[1] for c, x in samples),
        Counter(x[2] for c, x in samples if x[1] == 91),
    )
    print(Counter((x[1], y[1]) for _, x, y in seeds))
    Path("earlyturn-check.json").write_text(
        json.dumps({"timing": samples, "seeds": seeds}) + "\n"
    )
