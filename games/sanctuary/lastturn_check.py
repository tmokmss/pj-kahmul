import json
from collections import Counter
from itertools import product

from lastturn import Path, ThreadPoolExecutor, build, encode, rows, run

data = encode(Path("lastturn.txt").read_text())
assert build((11699, 1, 1))[: len(data)] == data


def test(case):
    if isinstance(case, int):
        r = next(rows(run(data, False, seed=case)))
    else:
        r = next(rows(run(build(case), False)))
    return case, r[:3], r[7]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timings = list(
            pool.map(test, product(range(11697, 11702), range(1, 6), range(1, 6)))
        )
        seeds = list(pool.map(test, range(137001, 137129)))
    for group in (timings, seeds):
        print(
            Counter(r[1] for _, r, _ in group),
            Counter(r[2] for _, r, _ in group if r[1] == 91),
        )
    Path("lastturn-check.json").write_text(
        json.dumps({"timing": timings, "seeds": seeds}) + "\n"
    )
