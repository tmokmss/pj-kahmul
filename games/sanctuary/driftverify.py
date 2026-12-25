import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from driftboost import new
from driftfall import base
from run import encode, rows, run

keys = [encode(Path(s + ".txt").read_text()) for s in ("driftboost", "driftsync")]


def test(c):
    if isinstance(c, int):
        return c, *[
            [
                next(rows(run(b[: 2 * t], False, seed=c)))[:15],
                next(rows(run(b, False, seed=c)))[:8],
            ]
            for b, t in zip([base, *keys], [1694, 1688, 1679])
        ]
    x, y, z = c
    t, h, u = 393 + x, 19 + y, 414 + z
    b = (
        new[:718]
        + encode(f"r{t - 359} rj{h}")[: 2 * (u - 359)]
        + encode("r") * max(0, u - t - h)
        + encode("uj18 r4 rjf61")
    )
    a = b[:942] + new[942:]
    d = b[:924] + new[942:]
    if c == (0, 0, 0):
        assert [a, d] == keys
    return c, *[next(rows(run(v, False)))[:8] for v in (a, d)]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        timing = list(pool.map(test, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(test, range(180001, 180129)))
    for i in (1, 2):
        print(Counter(z[i][2] for z in timing if z[i][1] == 91))
        print(
            Counter(
                (
                    s[i + 1][0][1],
                    s[1][0][2] - s[i + 1][0][2],
                    s[1][1][1],
                    s[i + 1][1][1],
                )
                for s in seeds
            )
        )
    Path("driftverify.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
