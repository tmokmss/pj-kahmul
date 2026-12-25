import json
from itertools import product

from dualfuse import a, encode
from fusejoin import Counter, Path, ThreadPoolExecutor, ast, joined, rows, run

best = next(
    z[-1] for z in ast.literal_eval(Path(".local/fusejoin").read_text()) if z[0] == 91
)
win = encode(Path("fusejoin.txt").read_text())
assert joined(best)[: len(win)] == win


def test(c):
    if isinstance(c, int):
        return c, *[next(rows(run(b, False, seed=c)))[:8] for b in (a, win)]
    i, j, k = c
    (x, y), n, h, t, u = best[-1]
    b = joined((*best[:-1], ((x + i, y + j), n + k, h - k, t, u)))
    return c, next(rows(run(b, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timing = list(pool.map(test, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(test, range(156001, 156129)))
    print(
        Counter(r[1] for _, r in timing), Counter(r[2] for _, r in timing if r[1] == 91)
    )
    print(Counter((s[1], t[1]) for _, s, t in seeds))
    Path("fusecheck.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
