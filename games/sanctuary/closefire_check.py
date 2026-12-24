import json
from collections import Counter
from itertools import product

from closefire import Path, ThreadPoolExecutor, encode, make, rows, run

data = encode(Path("closefire.txt").read_text())
assert make((11548, 11574, 11616))[: len(data)] == data


def test(case):
    if isinstance(case, int):
        r = next(rows(run(data, False, seed=case)))
    else:
        r = next(rows(run(make(case), False)))
    return case, r[:3], r[7]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timings = list(
            pool.map(
                test,
                product(range(11546, 11551), range(11572, 11577), range(11614, 11619)),
            )
        )
        seeds = list(pool.map(test, range(136001, 136129)))
    for group in (timings, seeds):
        print(
            Counter(r[1] for _, r, _ in group),
            Counter(r[2] for _, r, _ in group if r[1] == 91),
        )
    Path("closefire-check.json").write_text(
        json.dumps({"timing": timings, "seeds": seeds}) + "\n"
    )
