import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from random import Random

from phaseproof import new
from run import rows, run


def stairs(c):
    j, t, h, l, u, f = c
    v = bytearray(new)
    y = t + h + l + 2
    s = y + u + 1 + f
    for i in range(3374, 3494):
        k = (
            1
            if i < j or i in (t - 1, t + h, y - 1, y + u)
            else 68
            if t <= i < t + h or y <= i < y + u
            else 65
        )
        v[2 * i] = k + 128 * (j <= i < t or i in (s, s + 4))
        v[2 * i + 1] = 2 * int(i == s - 3) + int(i == s + 5)
    return v


def test(c):
    v = stairs(c)
    r = next(rows(run(v[:6990], False)))
    m = re.search(r"322,1648,56,(\d+),(\d+)", r[-1])
    if m and m[2] == "2":
        return r[4] > 80 * 512, r[3], r[4], r[7], r[8], c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    g = Random(3500)
    cases = [
        (
            g.randint(3380, 3384),
            g.randint(3402, 3411),
            g.randint(9, 16),
            g.randint(6, 18),
            g.randint(4, 13),
            g.randint(0, 5),
        )
        for _ in range(5500)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/gatestair").write_text(json.dumps(out))
