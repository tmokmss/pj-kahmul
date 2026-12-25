import json
import os
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from arcfire import encode, keyboard, rows, run, w
from arcpass import passage
from arcturn import turn

best = passage(7440, 1)[: 2 * 10856]


def verify_seed(seed):
    return [next(rows(run(v, False, seed=seed)))[:9] for v in (w, best)]


def menu(seed):
    out = []
    for op in ["rjo . ljo", "rijko . e ljo", "rijko . e l"]:
        v = w[: 2 * 1624] + encode(op)
        assert keyboard(v) == v
        out.append(next(rows(run(v, False, seed=seed)))[:10])
    return out


def timing(c):
    v = passage(*c)
    p = next(rows(run(v, False)))
    return c, p[:8]


def bomb(c):
    v = turn(c)[: 2 * 5576] + best[2 * 5576 :]
    p = next(rows(run(v + bytes(200), False)))
    return c, p[:8]


def inspect(v):
    a = list(rows(run(v)))
    return {
        "bombs": [
            next(
                p[:10]
                for p in a[5200:]
                if any(
                    s.startswith(f"322,{x},184,") and s.strip().endswith(",2")
                    for s in p[-1].split("|")
                )
            )
            for x in (368, 336)
        ],
        "cross": next(p[:11] for p in a[5850:] if p[3] < 320 * 512),
        "press": next(p[:17] for p in a[5900:] if p[16] == 501),
        "end": a[-1][:11],
    }


if __name__ == "__main__":
    assert best == encode(Path("arcpass.txt").read_text())
    seeds = range(229001, 229065)
    with ThreadPoolExecutor(5) as pool:
        data = {
            "unknown": dict(zip(seeds, pool.map(verify_seed, seeds))),
            "menu": dict(zip(seeds, pool.map(menu, seeds))),
            "timing": list(pool.map(timing, product(range(7403, 7485), range(1, 6)))),
            "bomb": list(
                pool.map(
                    bomb,
                    product(
                        range(5210, 5215), [3], range(5210, 5215), range(5214, 5219)
                    ),
                )
            ),
        }
    os.environ["HAZARDS"] = "1"
    data["compare"] = [inspect(v) for v in (w, best)]
    print(Counter((a[1], b[1]) for a, b in data["unknown"].values()))
    print(
        Counter(
            (a[1], a[5], b[5], c[5], a[2] - b[2]) for a, b, c in data["menu"].values()
        )
    )
    print(Counter((c[1], p[1], p[2]) for c, p in data["timing"] if p[1] == 91))
    print(Counter(p[2] for c, p in data["bomb"] if p[1] == 91))
    Path("arcproof.json").write_text(json.dumps(data) + "\n")
