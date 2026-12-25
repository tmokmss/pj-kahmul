import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from snakesupply import base

latest = encode(Path("dashfinal.txt").read_text())


def compare(seed):
    return [seed, *[next(rows(run(w, False, seed=seed)))[:15] for w in [base, latest]]]


def timing(c):
    a, b, s, e = c
    w = bytearray(latest + bytes(180))
    w[10464 * 2 : 10484 * 2] = base[10470 * 2 : 10490 * 2]
    for t in range(10464 + a, 10484 + b):
        w[2 * t] &= 127
        w[2 * t + 1] &= 127
    for t in [10628, 10668]:
        w[2 * t + 1] &= 252
    w[2 * (10628 + s) + 1] |= 1
    w[2 * (10668 + e) + 1] |= 2
    assert keyboard(w) == w
    r = next(rows(run(w, False)))
    return c, r[:9]


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as pool:
        a = list(pool.map(compare, range(224001, 224065)))
        b = list(pool.map(timing, product(range(-1, 2), repeat=4)))
    print(sum(x[1][1] == 91 for x in b), min(x[1][2] for x in b if x[1][1] == 91))
    Path("dashverify.json").write_text(json.dumps({"seeds": a, "timing": b}) + "\n")
