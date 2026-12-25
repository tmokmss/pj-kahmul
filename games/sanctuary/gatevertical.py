import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from phaseproof import new
from run import rows, run


def vertical(c):
    j, t, h, f = c
    v = bytearray(new)
    s = t + h + 1 + f
    for i in range(3374, 3494):
        k = 1 if i < j or i == t - 1 or i == t + h else 65 if i < t or i > t + h else 68
        v[2 * i] = k + 128 * (j <= i < t or i in (s, s + 4))
        v[2 * i + 1] = 2 * int(i == s - 3) + int(i == s + 5)
    return v


def test(c):
    v = vertical(c)
    r = next(rows(run(v[:6980], False)))
    m = re.search(r"322,1648,56,(\d+),(\d+)", r[-1])
    if m and m[2] == "2":
        return r[3], r[4], r[7], r[8], int(m[1]), c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = list(
        product(range(3375, 3385, 2), range(3396, 3414, 2), range(19, 31), range(10))
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/gatevertical").write_text(json.dumps(out))
