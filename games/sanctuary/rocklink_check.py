import json
from collections import Counter
from itertools import product

from rocklink import Path, ThreadPoolExecutor, ast, base, merge, rows, run
from run import encode

winner = encode(Path("rocklink.txt").read_text())


def verify(c):
    if isinstance(c, int):
        return c, *[next(rows(run(b, False, seed=c)))[:8] for b in (winner, base)]
    b = merge(c)
    r = next((r for r in rows(run(b[:7000])) if r[1] == 82), None)
    if r:
        z = next(rows(run(b[: 2 * r[0]] + base[6870:], False)))
        return c, r[:8], z[:8]
    return c, None, None


if __name__ == "__main__":
    entries = ast.literal_eval(Path(".local/rockend").read_text())
    cases = [
        (((-50, 2582, (11, 6, 23, 6)), 2, 47, i, 27, j), k)
        for i, j, k in product(range(17, 22), range(13, 18), range(2808, 2813))
    ]
    with ThreadPoolExecutor(6) as pool:
        checked = list(pool.map(verify, [z[-1] for z in entries]))
        timing = list(pool.map(verify, cases))
        seeds = list(pool.map(verify, range(148001, 148129)))
    for data in (checked, timing):
        print(
            Counter(z[1] if z else None for c, r, z in data),
            min((z[2], r[2]) for c, r, z in data if z and z[1] == 91),
        )
    print(Counter((x[1], y[1]) for _, x, y in seeds))
    Path("rocklink-check.json").write_text(
        json.dumps({"checked": checked, "timing": timing, "seeds": seeds}) + "\n"
    )
