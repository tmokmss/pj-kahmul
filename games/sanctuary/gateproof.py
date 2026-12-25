import json
import os
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gatefour import adjust
from gatestair import stairs
from phaseproof import new
from run import encode, rows, run

best = encode(Path("gatefour.txt").read_text())
slots = (6163, 6175, 6231, 6239)


def gates(v):
    a = list(rows(run(v)))
    return [
        (
            x,
            next(
                (
                    [r[0], r[2]]
                    for r in a[3350:5700]
                    if re.search(f"322,{x},[0-9]+,[0-9]+,2", r[-1])
                ),
                None,
            ),
        )
        for x in (1648, 1792, 1584, 864, 672, 368, 336)
    ]


def test(c):
    if isinstance(c, int):
        r = next(rows(run(best[:6358], False, seed=c)))
        return c, *[
            [
                bool(
                    re.search(
                        "322,1648,56,[0-9]+,2",
                        next(rows(run(v[: 2 * t], False, seed=c)))[-1],
                    )
                )
                if r[1] == 82
                else None,
                next(rows(run(v, False, seed=c)))[:8],
            ]
            for v, t in [(new, 3500), (best, 3484)]
        ]
    if len(c) == 4:
        v = adjust([i for i, k in zip(slots, c, strict=True) if k], 1)
        return c, next(rows(run(v, False)))[:17]
    x, y, z = c
    v = stairs((3383, 3406 + x, 9 - x, 13, 5 + y, 2 + z - y))[:6958] + best[6958:]
    if c == (0, 0, 0):
        assert v == best
    return c, next(rows(run(v, False)))[:8]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert adjust(slots, 1)[: len(best)] == best
    with ThreadPoolExecutor(5) as pool:
        checks = list(pool.map(test, product(range(-2, 3), repeat=3)))
        controls = list(pool.map(test, product(range(2), repeat=4)))
        seeds = list(pool.map(test, range(200001, 200129)))
    print(
        Counter(r[2] for c, r in checks if r[1] == 91),
        Counter(r[2] for c, r in controls if r[1] == 91),
    )
    print(Counter((x[0], y[0], x[1][1], y[1][1]) for _, x, y in seeds))
    Path("gateproof.json").write_text(
        json.dumps(
            {
                "checks": checks,
                "controls": controls,
                "seeds": seeds,
                "gates": [gates(new), gates(best)],
            }
        )
        + "\n"
    )
