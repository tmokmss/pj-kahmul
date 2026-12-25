from collections import Counter

from orbitreturn import (
    Path,
    ThreadPoolExecutor,
    base,
    finish,
    json,
    keyboard,
    product,
    rows,
    run,
)
from run import encode

best = encode(Path("orbitreturn.txt").read_text())


def trial(c):
    n, f, s = c
    b = finish((n, 72, f, s))
    assert keyboard(b) == b
    return [c, next(rows(run(b, False)))[:10]]


def compare(s):
    return [next(rows(run(b, False, seed=s)))[:10] for b in (base, best)]


if __name__ == "__main__":
    assert best == finish((90, 72, 14613, 14615))[: len(best)]
    with ThreadPoolExecutor(4) as pool:
        timing = list(
            pool.map(
                trial, product(range(88, 93), range(14611, 14616), range(14613, 14618))
            )
        )
        seeds = dict(
            zip(range(250001, 250065), pool.map(compare, range(250001, 250065)))
        )
    print(
        Counter(r[2] for c, r in timing if r[1] == 91),
        Counter((a[1], b[1]) for a, b in seeds.values()),
    )
    Path("orbitreturncheck.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
