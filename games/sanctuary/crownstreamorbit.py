import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownstreamsecond import second
from orbitjetcheck import best
from run import rows, run


def orbit(q):
    n, i, d = q
    v = second((13, 14814, 14866 if n == 5 else 14862))
    z = bytearray(v[: 2 * (14885 - n)] + best[2 * 14885 :])
    j = 2 * (i - n)
    z[j] = (z[j] & 115) | d
    z[j + 1] = (z[j + 1] & 127) | (d & 128)
    return bytes(z) + bytes(100)


def test(q):
    v = orbit(q)
    r = next(rows(run(v[: 2 * (15319 - q[0])], False)))
    if not r[7]:
        return
    hp = [
        max(0, int(s.split(",")[3]) - 899)
        for s in r[-1].split("|")
        if s.startswith("342,")
    ]
    if len(hp) != 8:
        return
    e = next(rows(run(v, False)))[:17] if r[16] >= 400 else []
    return [-r[16], sum(hp), q, hp, r[:17], e]


if __name__ == "__main__":
    jobs = list(product([2, 5], range(14886, 15168), [0, 128, 132, 136]))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(bool(t[-1]) for t in out), out[:1])
    Path("crownstreamorbit.json").write_text(json.dumps(out) + "\n")
