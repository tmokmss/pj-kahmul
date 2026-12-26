import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownstreamorbit import orbit
from run import rows, run

base = orbit((5, 15052, 128))


def last(q):
    i, d, n = q
    v = bytearray(base)
    for j in range(i, i + n):
        f = 128 * ((j - i) % 2 == 0)
        v[2 * j] = (v[2 * j] & 112) | d | f
        v[2 * j + 1] = (v[2 * j + 1] & 127) | f
    return bytes(v)


def test(q):
    v = last(q)
    r = next(rows(run(v[:30628], False)))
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
    jobs = list(product(range(15201, 15311), [1, 2, 4, 8], [1, 3, 5]))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(bool(t[-1]) for t in out), out[:1])
    Path("crownstreamlast.json").write_text(json.dumps(out) + "\n")
