import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitjet import base
from run import rows, run


def cool(q):
    i, n, d = q
    v = bytearray(base)
    v[2 * i + 1] |= 1
    v[2 * (i + n) + 1] |= 2
    for j in range(i + 1, i + n + 1):
        v[2 * j] &= 127
        v[2 * j + 1] &= 127
    if d:
        v[30267] &= 252
        v[2 * (15133 + d) + 1] |= 1
    return bytes(v)


def test(q):
    v = cool(q)
    r = next(rows(run(v[:30640], False)))
    if not r[7] or r[16] < 313:
        return
    hp = [
        max(int(n) - 899, 0) for n in re.findall(r"\|342,-?\d+,-?\d+,(\d+),21\b", r[-1])
    ]
    if sum(hp) > 30:
        return
    e = next(rows(run(v + bytes(40), False)))[:17] if r[16] >= 400 else []
    a = next(rows(run(v[:30506], False)))
    return [-r[16], sum(hp), -a[14], q, r[:17], hp, e]


if __name__ == "__main__":
    jobs = list(product(range(14886, 15123), [1, 2, 3, 4], [0, -2]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(bool(t[-1]) for t in out), out[:1])
    Path("orbitcool.json").write_text(json.dumps(out) + "\n")
