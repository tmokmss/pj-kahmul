import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitjetcheck import best
from run import rows, run


def stream(q):
    start, n, mask, d = q
    z = bytearray(best[: 2 * start])
    for i in range(start, start + n):
        a, b = best[2 * i : 2 * i + 2]
        if d:
            a = (a & 243) | d
        b = (b & 252) | (i == start) | ((i == start + n - 1) * 2)
        if mask & (1 << (i % 2)):
            z.extend((a | 160, b | 144, 0, 0, 0, 8))
        else:
            z.extend((a, b))
    return bytes(z) + best[2 * (start + n) :]


def test(q):
    v = stream(q)
    end = 14300 + (len(v) - len(best)) // 2
    r = next(rows(run(v[: 2 * end], False)))
    if r[7] < 21:
        return
    m = re.search(r"WaitTicks\(900, \d+, (\d+)\)", r[-1])
    if not m:
        return
    return [int(m[1]), q, r[:17]]


if __name__ == "__main__":
    jobs = list(
        product(range(14186, 14214, 4), range(4, 45, 4), [0, 1, 2, 3], [0, 4, 8])
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)), reverse=True)
    print(len(jobs), len(out), out[:1])
    Path("crownstream.json").write_text(json.dumps(out) + "\n")
