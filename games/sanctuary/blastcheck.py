import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastland import base, land
from run import encode, rows, run

best = encode(Path("blastland.txt").read_text())


def test(c):
    if isinstance(c, int):
        return c, *[next(rows(run(v, False, seed=c)))[:8] for v in [base, best]]
    x, y, z = c
    v = land((10640 + x, 10674 + y, 34 + z - y, 0))
    if c == (0, 0, 0):
        assert v[: len(best)] == best
    return c, next(rows(run(v, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        checks = list(pool.map(test, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(test, range(208001, 208129)))
    print(Counter(x[2] for _, x in checks if x[1] == 91))
    print(Counter((x[1], y[1]) for _, x, y in seeds))
    Path("blastcheck.json").write_text(
        json.dumps({"checks": checks, "seeds": seeds}) + "\n"
    )
