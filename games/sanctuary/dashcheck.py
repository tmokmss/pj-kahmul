import json
from collections import Counter
from itertools import product

from lastdash import Path, ThreadPoolExecutor, ast, best, dash, finish, rows, run
from run import encode

inputs = [
    encode(Path(n + ".txt").read_text()) for n in ("eyesalvo", "openfinish", "lastdash")
]
win = ast.literal_eval(Path(".local/lastdash").read_text())[0][-1]
assert inputs[1] == finish(best)[: len(inputs[1])]
assert inputs[2] == dash(win)[: len(inputs[2])]


def check(c):
    if isinstance(c, int):
        return c, *[next(rows(run(b, False, seed=c)))[:8] for b in inputs]
    i, j, k = c
    t, u, v, w = win
    b = dash((t + i, u + j, v + k, w))
    s = dash(win)
    for x, y in [(9981, i), (10404 - 38, j), (10423 - 38, k)]:
        s[2 * (x + y) + 1], s[2 * x + 1] = s[2 * x + 1], s[2 * (x + y) + 1]
    return c, *[next(rows(run(z, False)))[:8] for z in (b, s)]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timing = list(pool.map(check, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(check, range(155001, 155129)))
    for i in (1, 2):
        print(
            Counter(z[i][1] for z in timing),
            Counter(z[i][2] for z in timing if z[i][1] == 91),
        )
    print(Counter(tuple(r[1] for r in s[1:]) for s in seeds))
    Path("dashcheck.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
