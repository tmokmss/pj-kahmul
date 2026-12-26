import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitclimbside import side
from run import rows, run

base = side((15141, 15145, 0, 0))


def line(v, q):
    start, n, d, phase = q
    z = bytearray(v)
    for i in range(start, start + n):
        f = 128 * (i % 2 == phase)
        z[2 * i] = (z[2 * i] & (115 if d == 0 else 112)) | d | f
        z[2 * i + 1] = (z[2 * i + 1] & 127) | f
    return bytes(z)


def test(q):
    v = line(base, q)
    r = next(rows(run(v[:30634], False)))
    if not r[7] or r[4] > 51200:
        return
    hp = [
        max(0, int(s.split(",")[3]) - 899)
        for s in r[-1].split("|")
        if s.startswith("342,")
    ]
    if len(hp) == 8:
        return [sum(hp), q, hp, r[:17]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(range(15206, 15308), [4, 8, 12, 18, 26], [0, 2], [0, 1])
        if q[0] + q[1] <= 15314
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), [min(t[2][i] for t in out) for i in range(8)], out[:1])
    Path("orbitclimbline.json").write_text(json.dumps(out) + "\n")
