import json
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from orbitanchor import anchor
from run import rows, run


def cut(z, n, i):
    return z[: 2 * i] + z[2 * (i + n) :]


def test(q):
    z = anchor(q)
    a = list(rows(run(z[:30300]).split("@ 14870 ", 1)[1]))
    start = next((r for r in a if r[16] == 312), None)
    if not start or start[0] >= 15142:
        return []
    n = 15142 - start[0]
    pts = []
    for i in range(15134, 15145 - n):
        v = cut(z, n, i)
        r = next(rows(run(v[: 2 * (15319 - n)], False)))
        hp = [
            max(int(x) - 899, 0)
            for x in re.findall(r"\|342,-?\d+,-?\d+,(\d+),21\b", r[-1])
        ]
        if not r[7]:
            continue
        e = next(rows(run(v + bytes(50), False)))[:17] if r[16] >= 400 else []
        pts.append([-r[16], sum(hp), -n, q, i, start[:19], r[:17], hp, e])
    return pts


if __name__ == "__main__":
    jobs = list(
        {t[1]: t[2] for t in json.loads(Path("orbitanchor.json").read_text())}.values()
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(t for a in pool.map(test, jobs) for t in a)
    print(len(jobs), len(out), sum(bool(t[-1]) for t in out), out[:1])
    Path("orbitwalltime.json").write_text(json.dumps(out) + "\n")
