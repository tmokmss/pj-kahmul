import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from phaseproof import new
from run import rows, run


def jump(c):
    t, u, k = c
    v = bytearray(new)
    for i in range(t, t + u + k + 1):
        v[2 * i] = v[2 * i] & 128 | (68 if i < t + u else 1 if i == t + u else 65)
    return v


def test(c):
    v = jump(c)
    r = next(rows(run(v[:7320], False)))
    if r[7] >= 19 and r[3] < 1700 * 512:
        a = next(rows(run(v[:7198], False)))
        m = re.search(r"322,1792,136,(\d+)", a[-1])
        return int(m[1]) if m else 1001, r[3], r[4], r[7], c


if __name__ == "__main__":
    cases = list(product(range(3589, 3611), range(10), range(8, 49, 4)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/phasejump").write_text(json.dumps(out))
