import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run

base = encode(Path("firstcoast.txt").read_text())


def check(delta):
    b = bytearray(base)
    for i, j, d in zip((7230, 7247, 7269, 7530), (7231, 7254, 7488, 7530), delta):
        b[2 * (i - 1) : 2 * (j + 1)] = (
            base[2 * i - 2 : 2 * i] * (1 + d)
            + base[2 * i : 2 * j]
            + base[2 * j : 2 * j + 2] * (1 - d)
        )
    assert keyboard(b) == b and len(b) == len(base)
    r = next(rows(run(b, False)))
    return [delta, r[1], r[2], r[7]]


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(check, product(range(-1, 2), repeat=4)))
    print([r for r in out if r[1] == 91])
    Path("coastcheck.json").write_text(json.dumps(out) + "\n")
