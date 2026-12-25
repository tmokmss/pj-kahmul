import json
from itertools import product

from kickjoin import Counter, Path, ThreadPoolExecutor, a, ast, make, rows, run
from run import encode

b = encode(Path("kickjoin.txt").read_text())
best = ast.literal_eval(Path(".local/kickjoin").read_text())[0][-1]
assert b == make(best)


def test(c):
    if isinstance(c, int):
        return c, *[next(rows(run(x, False, seed=c)))[:8] for x in (a, b)]
    (i, t, f, s, j, k, n), u = best
    x, y, z = c
    data = make(((i, t, f + x, s + y, j + z, k, n), u))
    return c, next(rows(run(data, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timing = list(pool.map(test, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(test, range(157001, 157129)))
    print(
        Counter(r[1] for _, r in timing), Counter(r[2] for _, r in timing if r[1] == 91)
    )
    print(Counter((r[1], s[1]) for _, r, s in seeds))
    Path("kickcheck.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
