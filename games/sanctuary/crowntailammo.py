import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownstreamshot import shot
from orbitjetcheck import best
from run import rows, run


def ammo(q):
    start, end, d, delay = q
    z = bytearray(best)
    z[2 * 14195] = (z[2 * 14195] & 115) | d
    z[2 * 14195 + 1] = (z[2 * 14195 + 1] & 127) | (d & 128)
    for i in range(14198, min(14257, end + 1 + delay)):
        z[2 * i + 1] = (z[2 * i + 1] & 252) | (i == start) | 2 * (i == end)
    return bytes(z)


def test(q):
    v = ammo(q)
    r = next(rows(run(v[:28606], False)))
    m = re.search(r"WaitTicks\(900, 40, (\d+)\)", r[-1])
    if not m or r[7] != 21 or r[11] != 10:
        return
    return [r[2] - 299 + int(m[1]), -r[14], q, r[:17]]


if __name__ == "__main__":
    jobs = [
        (a, b, d, (14258 - b - 1) % 4 + skip)
        for a, b, d, skip in product(
            range(14198, 14210), range(14226, 14244), [0, 128, 132], [0, 4, 8]
        )
    ]
    assert ammo((14198, 14233, 0, 0)) == shot((36, 14195, 0))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1], next((t for t in out if t[1] <= -24), None))
    Path("crowntailammo.json").write_text(json.dumps(out) + "\n")
