import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastcause import best, fast
from run import rows, run


def test(c):
    if isinstance(c, int):
        return c, *[next(rows(run(v, False, seed=c)))[:8] for v in (best, fast)]
    v = bytearray(fast)
    for i, d in enumerate((*c, 0) if len(c) == 3 else c):
        t = 5971 + 6 * i
        v[2 * t] &= ~132
        if d is not None:
            v[2 * (t + d)] |= 132
    if c == (0, 0, 0):
        assert v == fast
    r = next(rows(run(v + bytes(150), False)))
    return c, r[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        checks = list(pool.map(test, product(range(-2, 3), repeat=3)))
        shots = list(pool.map(test, product([None, 0], repeat=4)))
        seeds = list(pool.map(test, range(215001, 215129)))
    print(Counter(x[2] for _, x in checks if x[1] == 91))
    print(Counter(x[2] for _, x in shots if x[1] == 91))
    print(Counter((x[1], y[1]) for _, x, y in seeds))
    Path("blastverify.json").write_text(
        json.dumps({"checks": checks, "shots": shots, "seeds": seeds}) + "\n"
    )
