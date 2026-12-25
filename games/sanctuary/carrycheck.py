import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from carryfinal import attack, base
from run import encode, rows, run

new = encode(Path("carryfinal.txt").read_text())


def trial(c):
    if isinstance(c, int):
        return c, *[next(rows(run(b, False, seed=c)))[:8] for b in (base, new)]
    x, y, z = c
    b = attack((0, 10965 + x, 34 + y, 3 + z, 1))
    if c == (0, 0, 0):
        assert b[: len(new)] == new
    return c, next(rows(run(b, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timing = list(pool.map(trial, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(trial, range(170001, 170129)))
    print(
        Counter(r[2] for c, r in timing if r[1] == 91),
        Counter((a[1], b[1]) for c, a, b in seeds),
    )
    Path("carrycheck.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
