import json
from collections import Counter
from itertools import product

from orbitbest import Path, ThreadPoolExecutor, ast, place, rows, run
from orbitmix import mix
from run import encode
from stonecheck import win

best = ast.literal_eval(Path(".local/orbitbest").read_text())[0][-1]
new = encode(Path("orbitbest.txt").read_text())
mid = encode(Path("orbitmix.txt").read_text())
assert place(best)[: len(new)] == new
assert (
    mix(ast.literal_eval(Path(".local/orbitmix").read_text())[0][-1])[: len(mid)] == mid
)


def trial(c):
    if isinstance(c, int):
        return c, *[next(rows(run(b, False, seed=c)))[:8] for b in (win, mid, new)]
    x, y, z = c
    t, p, q, i, k, l = best
    b = place((t, p + x, q + y, i + z, k, l))
    e = place(best)
    for n, s in [(10349, x), (10357, y)]:
        e[2 * n + 1], e[2 * (n + s) + 1] = e[2 * (n + s) + 1], e[2 * n + 1]
    for j in range(9349 + 96 - 2, 9349 + 96 + 2):
        e[2 * j] = int(j < 9349 + 96 + z)
    return c, *[next(rows(run(v, False)))[:8] for v in (b, e)]


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        timing = list(pool.map(trial, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(trial, range(159001, 159129)))
    for i in (1, 2):
        print(
            Counter(z[i][1] for z in timing),
            Counter(z[i][2] for z in timing if z[i][1] == 91),
        )
    print(Counter(tuple(x[1] for x in z[1:]) for z in seeds))
    Path("orbitcheck.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
