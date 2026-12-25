import ast
from collections import Counter

from stonefront import Path, ThreadPoolExecutor, base, encode, rows, run


def check(c):
    keys, t = c
    b = encode(keys) + base[2 * t :]
    r = next(rows(run(b, False)))
    return r[1], r[2], r[7], t


if __name__ == "__main__":
    o = ast.literal_eval(Path(".local/stonepilot").read_text())
    cases = [
        (z[-1], t)
        for z in o
        if z[0] <= -1255 and z[1] <= -30
        for t in range(2198, 2212)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = list(pool.map(check, cases))
    print(len(out), Counter(z[0] for z in out), sorted(out)[-2:])
    Path(".local/stonecarry").write_text(repr(out))
    wins = [(r, c) for r, c in zip(out, cases, strict=True) if r[0] == 91]
    if wins:
        from select_run import compact

        _, (keys, t) = min(wins)
        b = encode(keys) + base[2 * t :]
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("stonecarry.txt").write_text(compact(b[: 2 * n]))
