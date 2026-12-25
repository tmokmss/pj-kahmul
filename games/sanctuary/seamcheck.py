import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gateproof import best
from run import rows, run
from seamboost import boost
from seamglide import base
from seamright import move, wall_inputs


def check(c):
    if isinstance(c, int):
        return c, *[next(rows(run(v, False, seed=c)))[:8] for v in [best, base]]
    x, y, z = c
    v = boost((4048 + x, 6 + y - x, 4082 + z, 2))[:8178] + best[8188:]
    if c == (0, 0, 0):
        assert v == base
    r = next(rows(run(v, False)))
    return c, r[:8]


def wall(c):
    a = list(rows(run(move(c))))[3583:]
    return min((r[3] for r in a if r[4] > 112 * 512), default=None), any(
        r[-1].startswith("Running(290,") for r in a
    )


if __name__ == "__main__":
    cases = wall_inputs()
    with ThreadPoolExecutor(4) as pool:
        checks = list(pool.map(check, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(check, range(203001, 203129)))
        paths = list(pool.map(wall, cases))
    print(
        Counter(r[2] for c, r in checks if r[1] == 91),
        Counter((a[1], b[1]) for _, a, b in seeds),
    )
    print(min(x for x, y in paths if x), sum(y for x, y in paths))
    Path("seamcheck.json").write_text(
        json.dumps({"checks": checks, "seeds": seeds, "paths": paths}) + "\n"
    )
