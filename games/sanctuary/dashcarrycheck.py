import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from snakesupply import base

latest = encode(Path("dashcarry.txt").read_text())


def test(c):
    t, aim = c
    w = bytearray(latest + bytes(200))
    w[17880] &= 123
    w[17881] &= 127
    if t:
        w[t * 2] |= 128 + aim
        w[t * 2 + 1] |= 128
    assert keyboard(w) == w
    r = next(rows(run(w, False)))
    return [t, aim, r[:17]]


def compare(seed):
    return [seed, *[next(rows(run(v, False, seed=seed)))[:15] for v in [base, latest]]]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        a = list(pool.map(compare, range(225001, 225065)))
        b = list(pool.map(test, [(0, 0), *product(range(8928, 9248), [0, 4])]))
    print(b[0], sum(x[2][1] == 91 for x in b))
    Path("dashcarrycheck.json").write_text(json.dumps({"seeds": a, "one": b}) + "\n")
