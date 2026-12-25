from collections import Counter
from itertools import product

from presscurly import encode
from pressreverse import (
    Path,
    ThreadPoolExecutor,
    current,
    json,
    keyboard,
    reverse,
    rows,
    run,
)

selected = encode(Path("pressreverse.txt").read_text())


def trial(c):
    first, second, t = c
    b = reverse([first, second])[: 2 * t] + current[2 * 9982 :] + bytes(120)
    assert keyboard(b) == b
    return [c, next(rows(run(b, False)))[:10]]


def compare(seed):
    return [next(rows(run(b, False, seed=seed)))[:10] for b in (current, selected)]


if __name__ == "__main__":
    assert selected == reverse([9912, 9918])[: 2 * 9977] + current[2 * 9982 :]
    details = {}
    for c in ([], [9912], [9918], [9912, 9918], [9942]):
        states = list(rows(run(reverse(c) + current[2 * 9980 : 2 * 10020])))
        details[str(c)] = [
            next(r[:15] for r in states if r[16] == 501),
            [r[15] for r in states[9912:9956]],
        ]
    with ThreadPoolExecutor(6) as pool:
        timing = list(
            pool.map(
                trial, product(range(9910, 9915), range(9916, 9921), range(9975, 9980))
            )
        )
        seeds = dict(
            zip(range(248001, 248065), pool.map(compare, range(248001, 248065)))
        )
    print(
        Counter(r[2] for c, r in timing if r[1] == 91),
        Counter((a[1], b[1]) for a, b in seeds.values()),
        [(c, p[0][2]) for c, p in details.items()],
    )
    Path("pressreversecheck.json").write_text(
        json.dumps({"controls": details, "timing": timing, "seeds": seeds}) + "\n"
    )
