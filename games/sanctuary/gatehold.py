import json
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path

from gatepress import base
from run import rows, run
from select_run import compact


def hold(c):
    v = bytearray(base)
    for t in c:
        v[2 * t] &= 127
    return v


def test(c):
    v = hold(c)
    a = next(rows(run(v[:12934], False)))
    if a[1] == 85:
        e = next(rows(run(v, False)))
        return -e[1], e[2], e[15], c


if __name__ == "__main__":
    slots = [i for i in range(6091, 6245) if base[2 * i] & 128 and base[2 * i - 1] == 1]
    cases = [c for n in [1, 2] for c in combinations(slots, n)]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/gatehold").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        Path("gatehold.txt").write_text(compact(hold(out[0][-1])))
