import json
from collections import Counter
from itertools import product

from adaptive import live
from ceilingdoor import Path, ThreadPoolExecutor, compact, encode, fly, rows, run, src

new = encode(Path("ceilingdoor.txt").read_text())
assert fly((7212, 1, 30, 33, 3)) == new


def tunnel(r, actions):
    if r[1] != 85:
        return
    if r[-1].startswith(("Running(130", "WaitFade(130")):
        return "r"
    if r[3] >= 295 * 512 and r[10] & 8:
        return "d"
    if r[3] < 290 * 512 and (
        r[5] > 1300 or (r[6] > 0 and 460 * 512 <= r[4] < 464 * 512 and r[8])
    ):
        return "rj"
    return "r"


def control(c):
    t, j = c
    keys, r = live(compact(src[: 2 * t]) + f" rj{j}", tunnel, 140)
    result = (
        next(rows(run(encode(keys) + src[14688:], False)))[:8] if r[1] == 88 else None
    )
    return c, r[:8], result


def trial(c):
    if isinstance(c, int):
        return c, *[next(rows(run(b, False, seed=c)))[:8] for b in (src, new)]
    x, y, z = c
    b = fly((7212 + x, 1, 30 + y, 33 + z, 3))
    return c, next(rows(run(b, False)))[:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        timing = list(pool.map(trial, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(trial, range(162001, 162129)))
        feedback = list(pool.map(control, product(range(7212, 7220), range(1, 9))))
    print(
        Counter(z[1][1] for z in timing),
        Counter(z[1][2] for z in timing if z[1][1] == 91),
    )
    print(Counter(tuple(x[1] for x in z[1:]) for z in seeds))
    print(
        Counter(z[1][1] for z in feedback),
        Counter(z[2][2] for z in feedback if z[2] and z[2][1] == 91),
    )
    Path("ceilinglive.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds, "feedback": feedback}) + "\n"
    )
