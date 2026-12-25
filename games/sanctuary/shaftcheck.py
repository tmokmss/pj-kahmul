import json
from collections import Counter
from itertools import product
from subprocess import TimeoutExpired

from run import encode, rows, run
from shaftpress import Path, ThreadPoolExecutor, ast, make

old = encode(Path("earlydoor.txt").read_text())
new = encode(Path("shaftpress.txt").read_text())
best = ast.literal_eval(Path(".local/shaftpress").read_text())[0][-1]
assert new == make(best)


def finish(b, seed):
    try:
        return next(rows(run(b, False, seed=seed)))[:8]
    except TimeoutExpired:
        return [None, "timeout", *next(rows(run(b[:6798], False, seed=seed)))[:8]]


def trial(c):
    if isinstance(c, int):
        return c, *[finish(b, c) for b in (old, new)]
    (case, t), s, n = best
    i, j, k = c
    b = make(((case, t + i), s + j, n + k))
    return c, next(rows(run(b, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timing = list(pool.map(trial, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(trial, range(152001, 152129)))
    print(
        Counter(r[1] for _, r in timing), Counter(r[2] for _, r in timing if r[1] == 91)
    )
    print(Counter((s[1], t[1]) for _, s, t in seeds))
    Path("shaftcheck.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
