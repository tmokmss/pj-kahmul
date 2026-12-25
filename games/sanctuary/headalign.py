import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from openburst import base
from run import rows, run


def align(c):
    turn, j, start, hold = c
    b = bytearray(base[:18498])
    for t in range(9091, 9106):
        b[2 * t] = (b[2 * t] & 128) | (2 if t < turn else 1)
    for t in range(9138, 9154):
        b[2 * t] = (b[2 * t] & 191) | (64 if t < 9138 + j else 0)
    for t in range(start, min(start + hold, 9155)):
        b[2 * t + 1] = [1, 0, 2, 0][(t - start) % 4]
    return b


def test(c):
    b = align(c)
    r = next(rows(run(b, False)))
    if "900," in r[-1].split("|")[0]:
        n = 9249 - (299 - int(r[-1].split(")")[0].split(",")[-1]))
        e = next(rows(run(b[: 2 * n] + bytes([0, 1]), False)))
        return n, e[14], e[3], e[4], e[7], c


if __name__ == "__main__":
    assert align((9098, 7, 9155, 0)) == base[:18498]
    cases = list(
        product(range(9092, 9105), range(3, 13), range(9119, 9156, 4), [4, 16])
    )
    cases = [c for c in cases if c[2] + c[3] <= 9155 or c[2] == 9155 and c[3] == 4]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[0] for z in out), out[:2])
    Path(".local/headalign").write_text(json.dumps(out))
