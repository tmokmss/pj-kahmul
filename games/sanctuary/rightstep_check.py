import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product

from rightstep import Path, build, encode, rows, run

data = encode(Path("rightstep.txt").read_text())
assert build((0, 11, 13, 43)) == data


def replay(case):
    if isinstance(case, int):
        r = next(rows(run(data, False, seed=case)))
    else:
        r = next(rows(run(build((*case, 43)) + bytes(200), False)))
    return case, r[:3], r[7]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        results = list(pool.map(replay, product(range(3), range(9, 14), range(11, 16))))
        fresh = list(pool.map(replay, range(132001, 132129)))
    for group in (results, fresh):
        print(
            Counter(r[1] for _, r, _ in group),
            min((r[2] for _, r, _ in group if r[1] == 91), default=None),
        )
    Path("rightstep-check.json").write_text(
        json.dumps({"timing": results, "seeds": fresh}) + "\n"
    )
