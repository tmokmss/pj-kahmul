import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from arcfire import fire, measure


def turn(c):
    r, u, _f, _s = c
    v = fire(c)
    i = r + u + 1
    v[2 * i] &= 191
    v[2 * i + 1] &= 191
    return v


def probe(c):
    return measure(turn(c), c)


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = [
        c
        for c in product(
            range(5205, 5225), range(1, 5), range(5209, 5217, 2), range(5216, 5228, 2)
        )
        if c[3] > c[2] + 1
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(probe, cases)))
    print(
        len(cases),
        len(out),
        sum(r[0] < 1000 for r in out),
        sum(r[1] <= 968 for r in out),
        out[:3],
    )
    print([r for r in out if r[2] <= 3430 and r[1] <= 968][:3])
    Path(".local/arcturn").write_text(json.dumps(out))
