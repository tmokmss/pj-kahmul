import json
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from phasebat import bat
from run import rows, run
from select_run import compact


def aim(c):
    t, w, d = c
    v = bat((0, 11, 96))
    for i in range(t, t + w):
        v[2 * i] = v[2 * i] & 243 | d
    return v


def test(c):
    v = aim(c)
    a = next(rows(run(v[:20154], False)))
    eyes = re.findall(r"\|342,\d+,\d+,(\d+),", a[-1])
    left = sum(max(0, int(h) - 899) for h in eyes) if len(eyes) == 8 else 999
    if left == 0:
        e = next(rows(run(v, False)))
        return left, -e[1], e[2], e[15], c
    return left, 0, 0, 0, c


if __name__ == "__main__":
    cases = list(product(range(9956, 9999), range(1, 14), [0, 4, 8]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(cases), Counter(r[1] for r in out), out[:2])
    Path(".local/phaseaim").write_text(json.dumps(out))
    if out[0][1] == -91 and out[0][2] < 6490:
        v = aim(out[0][-1])
        t = next(r[0] for r in rows(run(v)) if r[1] == 91)
        Path("phaseaim.txt").write_text(compact(v[: 2 * t]))
