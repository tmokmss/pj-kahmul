import json
from collections import Counter
from itertools import product

from firstgate import encode
from firstthird import Path, ThreadPoolExecutor, join, rows, run

data = encode(Path("firstjoin.txt").read_text())
assert join(((4, 3726, 2), 32)) == data


def check(case):
    if isinstance(case, int):
        r = next(rows(run(data, False, seed=case)))
    else:
        i, n, d = case
        r = next(rows(run(join(((4, i, n), d)) + bytes(200), False)))
    return case, r[:3], r[7]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        tests = list(
            pool.map(check, product(range(3724, 3729), range(1, 6), range(30, 35)))
        )
        fresh = list(pool.map(check, range(133001, 133129)))
    for cases in (tests, fresh):
        print(
            Counter(r[1] for _, r, _ in cases),
            Counter(r[2] for _, r, _ in cases if r[1] == 91),
        )
    Path("firstjoin-check.json").write_text(
        json.dumps({"timing": tests, "seeds": fresh}) + "\n"
    )
