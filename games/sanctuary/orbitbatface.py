import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path

from orbitbatend import end
from run import rows, run


def face(q):
    z = bytearray(end((((14806, 8, 62), 14975, 132), 15290, 136)))
    for i in q:
        z[2 * i] = (z[2 * i] & 252) | (1 if z[2 * i] & 2 else 2)
    return bytes(z)


def test(q):
    v = face(q)
    r = next(rows(run(v[:30640], False)))
    if r[7] <= 0:
        return
    hp = [
        max(int(n) - 899, 0) for n in re.findall(r"\|342,-?\d+,-?\d+,(\d+),21\b", r[-1])
    ]
    if len(hp) > 0:
        return
    a = list(rows(run(v[:30656]).split("@ 15309 ", 1)[1]))
    t = next((x for x in a if x[16] == 400), None)
    if not t:
        return
    w = v[: 2 * t[0]] + v[30638:] + bytes(80)
    e = next(rows(run(w, False)))
    return [t[2], -e[1], q, t[:17], e[:17]]


if __name__ == "__main__":
    jobs = [q for k in range(4) for q in combinations(range(15297, 15315), k)]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("orbitbatface.json").write_text(json.dumps(out) + "\n")
