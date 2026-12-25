import json
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from bypassproof import b
from phaselead import lead
from run import rows, run

starts = [
    (9605, (9529, 55, 0, 80)),
    (9607, (9529, 54, 0, 56)),
    (9608, (9529, 51, 0, 80)),
]


def bat(c):
    n, x, y = c
    t, k = starts[n]
    v = lead(k)[: 2 * t] + b[19214:] + bytes(50)
    for i in range(10, 165):
        v[2 * (t + i)] = (4 if i < 90 else 8) + 128 * (
            x <= i < x + 28 and (i - x) % 2 == 0 or i >= y and (i - y) % 2 == 0
        )
    return v


def test(c):
    v = bat(c)
    t = starts[c[0]][0]
    r = next(rows(run(v[: 2 * (t + 269)], False)))
    if r[7] < 15:
        return
    dist = abs(r[3] - 56183) + abs(r[4] - 81976)
    if dist > 1200:
        return
    a = next(rows(run(v[: 2 * (t + 472)], False)))
    eyes = re.findall(r"\|342,\d+,\d+,(\d+),", a[-1])
    left = sum(max(0, int(h) - 899) for h in eyes) if len(eyes) == 8 else 999
    return left, dist, r[7], r[9], a[16], c


if __name__ == "__main__":
    cases = list(product(range(3), range(10, 40), range(90, 113)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(r[-1][0] for r in out), out[:3])
    Path(".local/phasebat").write_text(json.dumps(out))
