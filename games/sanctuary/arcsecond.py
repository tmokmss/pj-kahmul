import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from arccontrol import new
from run import rows, run


def fire(q):
    start, wait, length = q
    v = bytearray(new)
    for i in range(14799, 14890):
        if i < start:
            x = 2 + 128 * (i % 2 == 1 and i < start - 1)
        else:
            x = (1 if (i - start) % 4 == 0 else 2) + 128 * ((i - start) % 2 == 0)
        v[2 * i] = x
        v[2 * i + 1] = (
            (x & 128) + (i == start + wait) + 2 * (i == start + wait + length)
        )
    return bytes(v)


def test(q):
    v = fire(q)
    r = next(rows(run(v[: 2 * 14886], False)))
    if r[16] != 222:
        return
    a = list(rows(run(v[: 2 * 14887]).split("@ 14800 ", 1)[1]))
    t = next(r for r in a if r[16] == 222)
    z = v[: 2 * t[0]] + new[2 * 14887 :] + bytes(100)
    e = next(rows(run(z, False)))
    return [-e[1], e[2], t[2], q, t[:17], e[:17]]


if __name__ == "__main__":
    assert fire((14810, 4, 59)) == new
    jobs = list(product(range(14801, 14814), range(9), range(54, 68)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -91 for t in out), out[:1])
    Path("arcsecond.json").write_text(json.dumps(out) + "\n")
