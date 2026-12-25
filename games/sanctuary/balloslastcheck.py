from collections import Counter

from balloslast import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    last,
    product,
    rows,
    run,
)
from ballosreverse import selected
from shortorbit import base


def trial(c):
    first, second, shoot = c
    b = last((5, shoot, 16))
    b[2 * 12827 : 2 * 12830] = selected[2 * 12827 : 2 * 12830]
    for t in (first, second):
        b[t * 2] = b[t * 2] & 251 | 8
    assert keyboard(b) == b
    return [c, next(rows(run(b, False)))[:10]]


def compare(s):
    return [next(rows(run(b, False, seed=s)))[:10] for b in (selected, base)]


if __name__ == "__main__":
    assert base == last((5, 14252, 16))[: len(base)]
    with ThreadPoolExecutor(4) as pool:
        timing = list(
            pool.map(
                trial,
                product(range(12825, 12830), range(12827, 12832), range(14250, 14255)),
            )
        )
        seeds = dict(
            zip(range(249001, 249065), pool.map(compare, range(249001, 249065)))
        )
    print(
        Counter(r[2] for c, r in timing if r[1] == 91),
        Counter((a[1], b[1]) for a, b in seeds.values()),
    )
    Path("balloslastcheck.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
