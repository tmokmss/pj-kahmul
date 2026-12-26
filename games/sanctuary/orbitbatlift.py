import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from arceye import eye
from run import rows, run


def lift(q):
    shot, left, turn, start, boost = q
    z = bytearray(eye((shot, 14885, 15135, 15147)))
    for i in range(15120, 15166):
        j = 2 * (i - 2)
        if i < 15159:
            z[j] = (z[j] & 252) + (1 if left <= i < turn or start <= i < 15159 else 2)
        for k in (j, j + 1):
            z[k] = (z[k] & 191) + 64 * (i >= boost)
    return bytes(z)


def test(q):
    v = lift(q)
    r = next(rows(run(v[:30638], False)))
    if not r[7]:
        return
    hp = [
        int(n) - 899
        for n in re.findall(r"\|342,-?\d+,-?\d+,(\d+),21\b", r[-1])
        if int(n) >= 900
    ]
    e = next(rows(run(v + bytes(60), False)))[:17] if r[16] == 400 else []
    return [-r[16], sum(hp), -r[7], q, r[:17], hp, e]


if __name__ == "__main__":
    shots = [(14806, 8, 62), (14810, 4, 62)]
    assert lift((shots[0], 15130, 15135, 15147, 15159)) == eye(
        (shots[0], 14885, 15135, 15147)
    )
    jobs = list(
        product(
            shots,
            range(15123, 15132),
            range(15133, 15138),
            range(15143, 15150),
            range(15157, 15162),
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(bool(t[-1]) for t in out), out[:2])
    Path("orbitbatlift.json").write_text(json.dumps(out) + "\n")
