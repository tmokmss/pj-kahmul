import os
from collections import Counter
from itertools import product

from run import encode
from slopeblastfire import splice
from slopeblastpress import (
    Path,
    ThreadPoolExecutor,
    best,
    finish,
    json,
    keyboard,
    rows,
    run,
)
from slopeblastwall import cases

route = finish(([36, -4, 1, 2], 9754, 10), 10030)


def sample(s):
    return [next(rows(run(b, False, seed=s)))[:10] for b in (best, route)]


def offsets(c):
    j, k, d = c
    v = splice([7451, 0, [j, 7401, k, d], None])[: 2 * 7451] + route[2 * 7451 :]
    return [c, next(rows(run(v, False)))[:10]]


def trace(b):
    a = list(rows(run(b)))
    trigger = next(p for p in a[7400:] if "322,1584,200,968,2" in p[-1])
    return [
        trigger[:15],
        next(p[:15] for p in a if p[-1].startswith("Running(290,")),
        a[-1][:10],
    ]


if __name__ == "__main__":
    assert route == keyboard(route) == encode(Path("slopeblastpress.txt").read_text())
    assert cases[36][2] == [7391, 7401, 7411, 7442]
    assert route == splice(cases[36])[: 2 * 7451] + route[2 * 7451 :]
    with ThreadPoolExecutor(6) as pool:
        variants = list(
            pool.map(
                offsets,
                product(range(7389, 7394), range(7409, 7414), range(7440, 7445)),
            )
        )
        seeds = dict(
            zip(range(242001, 242065), pool.map(sample, range(242001, 242065)))
        )
    print(
        Counter(r[2] for _, r in variants if r[1] == 91),
        Counter((a[1], b[1]) for a, b in seeds.values()),
    )
    os.environ["HAZARDS"] = "1"
    result = {
        "timing": variants,
        "seeds": seeds,
        "old": trace(best),
        "new": trace(route),
    }
    print(result["old"], result["new"])
    Path("slopeblastcheck.json").write_text(json.dumps(result) + "\n")
