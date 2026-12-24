import json
from collections import Counter
from itertools import product

from maxdrops import Path, ThreadPoolExecutor, dodge, rows, run
from run import encode

data = encode(Path("charged.txt").read_text())
assert dodge((9691, 15, 10341, 58)) == data


def test(case):
    if isinstance(case, int):
        r = next(rows(run(data, False, seed=case)))
    else:
        r = next(rows(run(dodge(case), False)))
    return case, r[:3], r[7]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timings = list(
            pool.map(
                test,
                product(
                    range(9689, 9694), range(13, 18), range(10339, 10344), range(56, 61)
                ),
            )
        )
        seeds = list(pool.map(test, range(140001, 140129)))
    for group in (timings, seeds):
        print(
            Counter(r[1] for _, r, _ in group),
            Counter(r[2] for _, r, _ in group if r[1] == 91),
        )
    Path("charged-check.json").write_text(
        json.dumps({"timing": timings, "seeds": seeds}) + "\n"
    )
