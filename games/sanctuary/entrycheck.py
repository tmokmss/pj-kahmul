import json
from collections import Counter
from itertools import product

from entrymatch import Path, ThreadPoolExecutor, ast, build, rows, run
from run import encode
from stairfull import best, route

win = encode(Path("entrymatch.txt").read_text())
stair = encode(Path("stairfull.txt").read_text())
old = encode(Path("risefree.txt").read_text())
assert route(best) == stair
assert build(ast.literal_eval(Path(".local/entrymatch").read_text())[0][-1]) == win


def trial(c):
    if isinstance(c, int):
        return c, *[next(rows(run(b, False, seed=c)))[:8] for b in [old, stair, win]]
    i, j, k = c
    b = bytearray(win)
    for n in range(9184, 9222):
        b[2 * n] = (b[2 * n] & ~2) | (0 if 9184 + j <= n < 9184 + j + k else 2)
    b[2 * 8074 : 2 * 8105] = encode(f"rs4 rjs{i} rs rjs{26 - i}")
    s = bytearray(stair)
    s[2 * 7451 : 2 * 7468] = encode(f"r{i - 3} rj{19 - i} r")
    s[2 * 7858 : 2 * 7898] = encode(f"r7 rj{j - 17} r rj{31 - j + 18}")
    s[2 * 7950 : 2 * 7956] = encode(f"r{2 + k} d")
    if c == (6, 31, 3):
        assert s == stair and b == win
    return c, *[next(rows(run(x, False)))[:8] for x in (s, b)]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timing = list(pool.map(trial, product(range(4, 9), range(29, 34), range(1, 6))))
        seeds = list(pool.map(trial, range(150001, 150129)))
    for a in (1, 2):
        print(
            Counter(z[a][1] for z in timing),
            Counter(z[a][2] for z in timing if z[a][1] == 91),
        )
    print(Counter(tuple(u[1] for u in z[1:]) for z in seeds))
    Path("entrycheck.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
