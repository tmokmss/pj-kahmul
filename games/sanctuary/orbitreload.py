import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitbatend import end
from run import rows, run

base = end((((14806, 8, 62), 14975, 132), 15290, 136))


def reload_shot(q):
    i, d = q
    v = bytearray(base)
    v[2 * i] = (v[2 * i] & 115) | d
    v[2 * i + 1] = (v[2 * i + 1] & 127) | (d & 128)
    return bytes(v)


def test(q):
    v = reload_shot(q)
    r = next(rows(run(v[:30502], False)))
    if r[1] != 87 or r[16] != 313 or r[11] != 10 or r[14] < 9:
        return
    t = next(rows(run(v[:30638], False)))
    hp = [
        max(int(n) - 899, 0) for n in re.findall(r"\|342,-?\d+,-?\d+,(\d+),21\b", t[-1])
    ]
    return [-t[16], sum(hp), -r[14], q, r[:20], t[:20], hp]


if __name__ == "__main__":
    jobs = [
        (i, d)
        for i, d in product(
            [*range(14175, 14306), *range(14645, 14806), *range(14885, 15134)],
            (0, 128, 132, 136),
        )
        if base[2 * i] & 140 != d
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("orbitreload.json").write_text(json.dumps(out) + "\n")
