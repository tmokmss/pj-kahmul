import json
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from random import Random

from phaseproof import new
from run import rows, run


def drop(c):
    t, h, d, s = c
    v = bytearray(new)
    for i in range(3750, 3815):
        k = 1 if i < t else 65 if i < t + h else 72 if i == d else 8
        v[2 * i] = k + 128 * (i >= s and (i - s) % 2 == 0)
        v[2 * i + 1] = 2 * int(i == s - 1)
    return v


def test(c):
    v = drop(c)
    r = next(rows(run(v[:7630], False)))
    m = re.search(r"322,1584,200,(\d+)", r[-1])
    if m and int(m[1]) <= 988:
        return int(m[1]), r[3], r[4], r[7], c


if __name__ == "__main__":
    g = Random(6488)
    cases = []
    for _ in range(3800):
        t = g.randint(3750, 3763)
        h = g.randint(14, 31)
        d = t + h + g.randint(1, 8)
        cases.append((t, h, d, g.randint(3783, 3799)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/phasedrop").write_text(json.dumps(out))
