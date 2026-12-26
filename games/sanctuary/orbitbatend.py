import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitbatshot import change
from run import rows, run


def end(q):
    prev, i, d = q
    z = bytearray(change(prev))
    z[2 * i] = (z[2 * i] & 115) | d
    z[2 * i + 1] = (z[2 * i + 1] & 127) | (d & 128)
    return bytes(z)


def test(q):
    v = end(q)
    r = next(rows(run(v[:30638], False)))
    if not r[7]:
        return
    hp = [
        max(int(n) - 899, 0) for n in re.findall(r"\|342,-?\d+,-?\d+,(\d+),21\b", r[-1])
    ]
    e = next(rows(run(v + bytes(60), False)))[:17] if not sum(hp) else []
    return [-r[16], sum(hp), -r[7], q, r[:17], hp, e]


if __name__ == "__main__":
    cases = {}
    for t in json.loads(Path("orbitbatshot.json").read_text()):
        cases.setdefault(tuple(t[5]), t[3])
    jobs = []
    for prev in list(cases.values())[:5]:
        z = change(prev)
        jobs.extend(
            (prev, i, d)
            for i, d in product(range(15205, 15317), [0, 128, 132, 136])
            if z[2 * i] & 140 != d
        )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(bool(t[-1]) for t in out), out[:1])
    Path("orbitbatend.json").write_text(json.dumps(out) + "\n")
