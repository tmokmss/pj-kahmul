import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitreload import reload_shot
from run import rows, run

base = reload_shot((15029, 132))


def jet(q):
    begin, stop, right, flip = q
    z = bytearray(base)
    for i in range(15295, 15304):
        for p in (2 * i, 2 * i + 1):
            z[p] = (z[p] & 191) | 64 * (begin <= i < stop or i >= right)
        if begin <= i < stop:
            z[2 * i] = (z[2 * i] & 243) | 4
        elif i >= right:
            z[2 * i] = (z[2 * i] & 240) | 2
    if flip:
        z[2 * flip] = (z[2 * flip] & 252) | (1 if z[2 * flip] & 2 else 2)
    return bytes(z)


def test(q):
    v = jet(q)
    r = next(rows(run(v[:30640], False)))
    if not r[7]:
        return
    hp = [
        int(n) - 899
        for n in re.findall(r"\|342,-?\d+,-?\d+,(\d+),21\b", r[-1])
        if int(n) >= 900
    ]
    e = next(rows(run(v + bytes(40), False)))[:17] if r[16] >= 400 else []
    return [-r[16], sum(hp), q, r[:17], hp, e]


def candidates():
    return [
        (i, j, k, f)
        for i, j, k, f in product(
            range(15295, 15299),
            range(15296, 15303),
            range(15297, 15305),
            [0, *range(15295, 15314)],
        )
        if i < j < k
    ]


if __name__ == "__main__":
    jobs = candidates()
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(bool(t[-1]) for t in out), out[:1])
    Path("orbitjet.json").write_text(json.dumps(out) + "\n")
