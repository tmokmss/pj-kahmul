import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from arceye import eye
from run import rows, run


def change(q):
    shot, i, d = q
    z = bytearray(eye((shot, 14885, 15135, 15147)))
    z[i * 2] = (z[i * 2] & 115) | d
    z[i * 2 + 1] = (z[i * 2 + 1] & 127) | (d & 128)
    return bytes(z)


def test(q):
    v = change(q)
    r = next(rows(run(v[: 2 * 15319], False)))
    if r[7] == 0:
        return
    hp = [
        max(0, int(n) - 899) for n in re.findall(r"\|342,-?\d+,-?\d+,(\d+),21\b", r[-1])
    ]
    e = next(rows(run(v + bytes(60), False)))[:17] if r[16] == 400 else []
    return [-r[16], sum(hp), -r[7], q, r[:17], hp, e]


if __name__ == "__main__":
    jobs = []
    for shot in [(14806, 8, 62), (14810, 4, 62)]:
        z = eye((shot, 14885, 15135, 15147))
        for i, d in product(
            [*range(14886, 15134), *range(15146, 15170)], (0, 128, 132, 136)
        ):
            if z[2 * i] & 140 != d:
                jobs.append((shot, i, d))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(bool(t[-1]) for t in out), out[:2])
    Path("orbitbatshot.json").write_text(json.dumps(out) + "\n")
