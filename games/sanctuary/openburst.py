import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run

base = encode(Path("carryfinal.txt").read_text())


def burst(c):
    start, end, j, d = c
    b = bytearray(base[:18498])
    for t in range(9116, 9156):
        move = b[2 * t] & 3
        vertical = 8 if d == 1 and t >= 9134 else 0 if d == 2 else 4
        b[2 * t] = (
            move
            | vertical
            | (64 if 9138 <= t < 9138 + j else 0)
            | (128 if t % 2 == 0 else 0)
        )
    for t in range(start, end):
        b[2 * t + 1] = [1, 0, 2, 0][(t - start) % 4]
    return b


def test(c):
    b = burst(c)
    r = next(rows(run(b, False)))
    if "900," in r[-1].split("|")[0]:
        a = next(rows(run(b[:18476], False)))
        return -int("900," in a[-1].split("|")[0]), r[3] // 512, r[7], c


if __name__ == "__main__":
    cases = list(product(range(9119, 9156, 4), [9147, 9151, 9155], range(15), range(3)))
    cases = [c for c in cases if c[0] < c[1]]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[0] for z in out), out[:2])
    Path(".local/openburst").write_text(json.dumps(out))
