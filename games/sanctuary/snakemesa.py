import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from snakedouble import rows, run, shots

z = shots((8193, 2, 1, 0))


def loot(q):
    i, n, k = q
    v = bytearray(z[: 2 * 7956])
    for j in range(i, i + n):
        v[2 * j] &= 127
        v[2 * j + 1] &= 127
    for j in range(k, 7956):
        v[2 * j] &= 127
        v[2 * j + 1] &= 127
    v[2 * k + 1] |= 1
    return bytes(v)


def test(q):
    r = next(rows(run(loot(q), False)))
    if (
        r[11] != 10
        or r[12] != 2
        or r[3] > 1680 * 512
        or "322,1792,136,964,2" not in r[-1]
    ):
        return
    return [-r[13], q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product(range(7788, 7876, 2), [0, 2, 4, 8, 12], range(7800, 7940, 10))
        if q[0] + q[1] <= q[2]
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("snakemesa.json").write_text(json.dumps(out) + "\n")
