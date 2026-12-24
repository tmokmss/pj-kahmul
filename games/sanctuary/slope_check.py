import itertools
import json
from concurrent.futures import ThreadPoolExecutor

from bounds import Path, encode, prefix, rows, run

keys = encode(Path("slope.txt").read_text())


def measure(case):
    data, seed = case
    trace = list(rows(run(data, seed=seed)))

    def first(x, y):
        return next(
            (
                r[:10]
                for r in trace
                if r[1] == 80 and r[7] and r[3] <= x * 512 and r[4] >= y * 512
            ),
            None,
        )

    return (
        first(70, 256),
        first(61, 380),
        next((r[:10] for r in trace if r[1] == 81), None),
        trace[-1][:10],
    )


def alter(offsets):
    a, b, c, d = offsets
    moves = f"l{51 + a} lj{3 + b - a} l{36 + c - b} lj{10 + d - c} l{31 - d} .42"
    return prefix + encode(moves) + keys[2 * 389 :]


if __name__ == "__main__":
    assert alter((0, 0, 0, 0)) == keys
    cases = list(itertools.product(range(-1, 2), repeat=4))
    with ThreadPoolExecutor(6) as pool:
        seeds = range(95411, 95427)
        holdout = dict(
            zip(seeds, pool.map(measure, [(keys, s) for s in seeds]), strict=True)
        )
        timings = list(
            zip(
                cases,
                pool.map(measure, [(alter(x), 12345) for x in cases]),
                strict=True,
            )
        )
    for group in [list(holdout.values()), [r for c, r in timings]]:
        print(
            len(group),
            sum(bool(r[0] and r[0][2] < 140) for r in group),
            sum(bool(r[1] and r[1][2] == 174) for r in group),
            sum(bool(r[2]) for r in group),
            sum(r[3][1] == 91 for r in group),
        )
    Path("slope-check.json").write_text(
        json.dumps({"holdout": holdout, "timings": timings}) + "\n"
    )
