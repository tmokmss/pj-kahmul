import json
from itertools import product

from backclear import clear
from backsave import Counter, Path, ThreadPoolExecutor, base, encode, rows, run, save
from backtalk import approach

new = encode(Path("backsave.txt").read_text())
old = encode(Path("eyefinish.txt").read_text())
assert clear(((6276, 3, 15, 6290), -2))[: len(base)] == base
assert save((5514, 14))[: len(new)] == new
assert approach((4163, 35, 96))[:8684] == new[:8684]


def trial(c):
    if isinstance(c, int):
        return c, *[next(rows(run(b, False, seed=c)))[:8] for b in (old, base, new)]
    x, y, z = c
    early = approach((4163 + x, 35 + y, 96 + z))[:8684] + new[8684:]
    late = clear(((6276 + x, 3, 15 + y, 6290), -2 + z))
    late[:12000] = new[:12000]
    return c, *[next(rows(run(b, False)))[:8] for b in (early, late)]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timing = list(pool.map(trial, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(trial, range(161001, 161129)))
    for i in (1, 2):
        print(
            Counter(z[i][1] for z in timing),
            Counter(z[i][2] for z in timing if z[i][1] == 91),
        )
    print(Counter(tuple(x[1] for x in z[1:]) for z in seeds))
    Path("backverify.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
