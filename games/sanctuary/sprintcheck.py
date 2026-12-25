import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from ballosseed import compare
from run import encode, rows, run
from sprintgate import base
from sprinttrim import finish

new = encode(Path("sprinttrim.txt").read_text())


def test(c):
    if isinstance(c, int):
        return c, *[next(rows(run(b, False, seed=c)))[:8] for b in (base, new)]
    i, k, j = c
    b = finish(((0, 3 + i, 50, 12 + k, 3 + j), 0, 1, 1), 111, 185596)
    if c == (0, 0, 0):
        assert new == b
    return c, next(rows(run(b, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timing = list(pool.map(test, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(test, range(190001, 190129)))
    print(
        Counter(r[2] for _, r in timing if r[1] == 91),
        Counter((a[1], b[1]) for _, a, b in seeds),
        flush=True,
    )
    Path("sprintcheck.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
    compare(("highjoin", "sprinttrim"), 191001, "sprintroom.json")
