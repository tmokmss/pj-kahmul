import json
from collections import Counter
from itertools import product

from dropxp import Path, ThreadPoolExecutor, build, rows, run
from firstgate import encode

data = encode(Path("dropxp.txt").read_text())
assert build((0, 38, 16, 15)) == data


def check(case):
    if isinstance(case, int):
        r = next(rows(run(data, False, seed=case)))
    else:
        r = next(rows(run(build((0, *case)) + bytes(200), False)))
    return case, r[:3], r[7]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        tests = list(
            pool.map(check, product(range(36, 41), range(14, 19), range(13, 18)))
        )
        fresh = list(pool.map(check, range(134001, 134129)))
    for cases in (tests, fresh):
        print(
            Counter(r[1] for _, r, _ in cases),
            Counter(r[2] for _, r, _ in cases if r[1] == 91),
        )
    Path("dropxp-check.json").write_text(
        json.dumps({"timing": tests, "seeds": fresh}) + "\n"
    )
