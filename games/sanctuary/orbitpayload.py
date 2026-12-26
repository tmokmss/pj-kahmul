import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitjet import base
from run import rows, run


def payload(q):
    i, n, d = q
    v = bytearray(base)
    for k in (15250, 15253):
        v[2 * k + 1] &= 252
    v[2 * i - 1] |= 1
    v[2 * (i + n - 1) + 1] |= 2
    v[2 * i - 2] &= 127
    v[2 * i - 1] &= 127
    v[2 * i] = (v[2 * i] & 115) | 128 | d
    v[2 * i + 1] |= 128
    return bytes(v)


def test(q):
    v = payload(q)
    r = next(rows(run(v[:30640], False)))
    if not r[7]:
        return
    hp = [
        max(0, int(n) - 899) for n in re.findall(r"\|342,-?\d+,-?\d+,(\d+),21\b", r[-1])
    ]
    e = next(rows(run(v + bytes(40), False)))[:17] if r[16] >= 400 else []
    return [-r[16], sum(hp), q, r[:17], hp, e]


if __name__ == "__main__":
    assert payload((15251, 3, 0)) == base
    jobs = list(product(range(15206, 15305), range(1, 11, 2), (0, 4, 8)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(bool(t[-1]) for t in out), out[:1])
    Path("orbitpayload.json").write_text(json.dumps(out) + "\n")
