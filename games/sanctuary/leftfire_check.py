import json
from collections import Counter
from itertools import product

from leftfire import Path, ThreadPoolExecutor, build, encode, rows, run

data = encode(Path("leftfire.txt").read_text())
assert build((11620, 9, 1, 11719, 2))[: len(data)] == data


def test(case):
    if isinstance(case, int):
        r = next(rows(run(data, False, seed=case)))
    else:
        i, n, t = case
        r = next(rows(run(build((i, n, 1, t, 2)), False)))
    return case, r[:3], r[7]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timings = list(
            pool.map(
                test, product(range(11618, 11623), range(7, 12), range(11717, 11722))
            )
        )
        seeds = list(pool.map(test, range(135001, 135129)))
    for group in (timings, seeds):
        print(
            Counter(r[1] for _, r, _ in group),
            Counter(r[2] for _, r, _ in group if r[1] == 91),
        )
    Path("leftfire-check.json").write_text(
        json.dumps({"timing": timings, "seeds": seeds}) + "\n"
    )
