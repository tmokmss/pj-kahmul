import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from lefteight import eight
from leftorbit import base
from leftskip import skip
from run import encode, rows, run

new = encode(Path("lefteight.txt").read_text())


def trial(c):
    if isinstance(c, int):
        return c, *[next(rows(run(b, False, seed=c)))[:8] for b in (base, new)]
    i, j, k = c
    a = skip((10187 + i, 21 + j - i, 10192 + k, 6)) + new[20676:]
    b = eight((111 + i, -6 + j, 10983 + k, 1, 1))
    if c == (0, 0, 0):
        assert a == new == b[: len(new)]
    return c, *[next(rows(run(x, False)))[:8] for x in (a, b)]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timing = list(pool.map(trial, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(trial, range(167001, 167129)))
    for i in [1, 2]:
        print(Counter(z[i][2] for z in timing if z[i][1] == 91))
    print(Counter(tuple(r[1] for r in z[1:]) for z in seeds))
    Path("leftcheck.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
