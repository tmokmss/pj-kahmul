import json
from collections import Counter
from itertools import product

from pressfall import Path, ThreadPoolExecutor, a, edit, rows, run
from run import encode

data = encode(Path("pressfall.txt").read_text())
assert edit((6828, 42, 6886))[:13962] + a[14054:] == data


def test(case):
    if isinstance(case, int):
        r = next(rows(run(data, False, seed=case)))
    else:
        r = next(rows(run(edit(case)[:13962] + a[14054:], False)))
    return case, r[:3], r[7]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timings = list(
            pool.map(test, product(range(6826, 6831), range(40, 45), range(6884, 6889)))
        )
        seeds = list(pool.map(test, range(139001, 139129)))
    for group in (timings, seeds):
        print(
            Counter(r[1] for _, r, _ in group),
            Counter(r[2] for _, r, _ in group if r[1] == 91),
        )
    Path("pressfall-check.json").write_text(
        json.dumps({"timing": timings, "seeds": seeds}) + "\n"
    )
