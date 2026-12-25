import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import rows, run
from snakesupply import base


def attack(c):
    turn, stop, side, j = c
    v = bytearray(base)
    for i in range(8768, 8825):
        v[2 * i] = (v[2 * i] & 252) | (
            2 if i < turn else 1 if i < stop else 2 if side else 0
        )
    for i in range(8825, 8839):
        v[2 * i] &= 191
        v[2 * i + 1] &= 191
        if i < 8825 + j:
            v[2 * i] |= 64
            v[2 * i + 1] |= 64
    if side:
        for i in range(8841, 8933):
            if v[2 * i] & 3:
                v[2 * i] ^= 3
    return v


def scan(c):
    v = attack(c)
    r = next(rows(run(v[:17866], False)))
    if "|340," not in r[-1]:
        return
    boss = list(map(int, r[-1].split("|340,")[1].split("|")[0].split(",")))
    return boss[2], boss[0], r[3], r[7], c


if __name__ == "__main__":
    cases = list(
        product(
            range(8771, 8790), range(8811, 8826, 2), range(2), [1, 3, 5, 7, 9, 11, 13]
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(scan, cases)))
    print(len(out), out[:3], sum(x[0] == 0 for x in out))
    Path(".local/dashside").write_text(json.dumps(out))
