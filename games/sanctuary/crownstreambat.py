import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownstreamstop import stop
from run import rows, run


def bat(q):
    p, i, d = q
    z = bytearray(stop((14195, 0, p, 1)))
    z[2 * i] = (z[2 * i] & 115) | d
    z[2 * i + 1] = (z[2 * i + 1] & 127) | (d & 128)
    return bytes(z[:29280] + z[29282:]) + bytes(80)


def test(q):
    v = bat(q)
    r = next(rows(run(v[:30636], False)))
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
    base = stop((14195, 0, 14229, 1))
    jobs = [
        q
        for q in product([14229, 14230], range(14886, 15168), [0, 128, 132, 136])
        if base[2 * q[1]] & 140 != q[2]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(bool(t[-1]) for t in out), out[:1])
    Path("crownstreambat.json").write_text(json.dumps(out) + "\n")
