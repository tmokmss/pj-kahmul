import json
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path

from gatechest import chest
from run import rows, run
from select_run import compact

base = chest(
    ([[3484, 3479, 961228, -780, [3383, 3406, 9, 13, 5, 2]], 1], 0, 4762, 4, 5)
)


def press(c):
    v = bytearray(base)
    for t in c:
        v[2 * t + 1] = 0
        v[2 * t + 5] = 0
    return v


def test(c):
    v = press(c)
    a = next(rows(run(v[:12934], False)))
    if a[1] == 85:
        r = next(rows(run(v, False)))
        return -r[1], r[2], r[15], c


if __name__ == "__main__":
    slots = [
        i for i in range(6090, 6245) if base[2 * i + 1] == 1 and base[2 * i + 5] == 2
    ]
    cases = [c for n in [1, 2] for c in combinations(slots, n)]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/gatepress").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        Path("gatepress.txt").write_text(compact(press(out[0][-1])))
