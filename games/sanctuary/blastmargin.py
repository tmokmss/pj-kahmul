import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastproof import new
from blastwall import wall
from run import encode, rows, run

best = encode(Path("blastwall.txt").read_text())


def test(c):
    if isinstance(c, int):
        return c, *[next(rows(run(v, False, seed=c)))[:8] for v in [new, best]]
    x, y, z = c
    v = wall((5952 + x, 4 + y - x, 5960 + z, 4))
    if c == (0, 0, 0):
        assert v[: len(best)] == best
    return c, next(rows(run(v, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        checks = list(pool.map(test, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(test, range(213001, 213129)))
    print(Counter(x[2] for _, x in checks if x[1] == 91))
    print(Counter((x[1], y[1]) for _, x, y in seeds))
    Path("blastmargin.json").write_text(
        json.dumps({"checks": checks, "seeds": seeds}) + "\n"
    )
