import json
from collections import Counter
from itertools import product

from ceilingmenu import Path, ThreadPoolExecutor, encode, menu, rows, run, src

best = encode(Path("ceilingmenu.txt").read_text())
assert menu((7212, 45, 1)) == best


def trial(c):
    if isinstance(c, int):
        return c, *[next(rows(run(b, False, seed=c)))[:8] for b in (src, best)]
    a, n, d, h = c
    t = 7212
    start = "rji" if a == 0 else "rj ri"
    cmd = start + f" .{n} e " + ("r " * d) + f"rj{h} r d"
    b = src[: 2 * t] + encode(cmd) + src[14622:]
    r = next(rows(run(b, False)))
    return c, r[:8]


def comparison(cmd):
    b = src[:14424] + encode(cmd + " rj45 r d") + src[14622:]
    a = list(rows(run(b)))
    t = 7212 + len(encode(cmd)) // 2
    return [r[:11] for r in (a[t], a[t + 15], a[t + 45], a[t + 47], a[-1])]


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        timing = list(
            pool.map(trial, product([0, 1], [1, 8, 30, 60], range(4), range(41, 51)))
        )
        seeds = list(pool.map(trial, range(163001, 163129)))
    print(Counter(tuple(x[1] for x in z[1:]) for z in seeds))
    print(Counter((c[0], c[2]) for c, r in timing if r[1] == 91))
    print(Counter(r[2] for c, r in timing if r[1] == 91))
    Path("ceilingcheck.json").write_text(
        json.dumps(
            {
                "timing": timing,
                "seeds": seeds,
                "compare": {
                    cmd: comparison(cmd)
                    for cmd in ["rj r", "rji . e", "rji .8 e", "rji .30 e"]
                },
            }
        )
        + "\n"
    )
