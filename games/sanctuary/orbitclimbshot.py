import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitclimbfuel import fuel
from run import rows, run

data = json.loads(Path("orbitclimbfuel.json").read_text())
sources = {
    n: fuel(
        min((r for r in data if r[2][0][1] == n), key=lambda t: t[0] + 40 * len(t[4]))[
            2
        ]
    )
    for n in [4, 6]
}


def shoot(q):
    n, start, stop, dir1, dir2 = q
    v = bytearray(sources[n])
    for i in range(15122 - n, 15161 - n):
        v[2 * i + 1] &= 252
    for i in range(start - 1, start + 6):
        k = 2 * (i - n)
        d = {start: dir1, start + 4: dir2}.get(i, 0)
        v[k] = (v[k] & 115) | d
        v[k + 1] = (v[k + 1] & 127) | (d & 128)
    v[2 * (start - n - 1) + 1] |= 1
    v[2 * (stop - n) + 1] |= 2
    return bytes(v)


def test(q):
    n = q[0]
    z = shoot(q)
    r = next(rows(run(z[: 2 * (15319 - n)], False)))
    if not r[7]:
        return
    hp = [
        max(0, int(s.split(",")[3]) - 899)
        for s in r[-1].split("|")
        if s.startswith("342,")
    ]
    if len(hp) != 8:
        return
    return [sum(hp), sum(hp[5:]), q, hp, r[:17]]


if __name__ == "__main__":
    jobs = [
        (n, start, start + gap, a, b)
        for n, start, gap, a, b in product(
            [4, 6], range(15131, 15152), [3, 5, 7, 9], [128, 132, 136], [128, 132, 136]
        )
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[1] == 0 for r in out), out[:1])
    Path("orbitclimbshot.json").write_text(json.dumps(out) + "\n")
