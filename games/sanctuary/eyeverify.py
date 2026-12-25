import json
from collections import Counter
from itertools import product

from eyefinish import Path, ThreadPoolExecutor, bat, encode, finish, rows, run

new = encode(Path("eyefinish.txt").read_text())
old = encode(Path("orbitbest.txt").read_text())
assert new == finish((11140, 11168, 11143, 100, 1))[: len(new)]


def trial(c):
    if isinstance(c, int):
        return c, *[next(rows(run(b, False, seed=c)))[:8] for b in (old, new)]
    x, y, z = c
    end = finish((11140 + x, 11168 + y, 11143 + z, 100, 1))
    early = bat((5 + x, 10039 + y, 99 + z - y, 8))
    early[22232:] = finish((11140, 11168, 11143, 100, 1))[22232:]
    return c, *[next(rows(run(b, False)))[:8] for b in (end, early)]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timing = list(pool.map(trial, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(trial, range(160001, 160129)))
    for i in (1, 2):
        print(
            Counter(z[i][1] for z in timing),
            Counter(z[i][2] for z in timing if z[i][1] == 91),
        )
    print(Counter(tuple(x[1] for x in z[1:]) for z in seeds))
    Path("eyeverify.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
