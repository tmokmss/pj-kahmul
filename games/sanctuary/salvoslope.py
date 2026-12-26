import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import rows, run
from salvoarc import base
from salvoledge import ledge


def slope(q):
    start, n, back, down = q
    v = bytearray(ledge((8202, 8222, down)))
    for i in range(start, min(start + n + back, 8242)):
        v[2 * i] |= 2 if i < start + n else 1
    return bytes(v)


def test(q):
    v = slope(q) + base[2 * 8242 : 2 * 8244]
    r = next(rows(run(v, False)))
    if re.search(r"\|322,1584,200,\d+,2\b", r[-1]):
        return [abs(r[3] - 813346), q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(
        product(range(8198, 8225, 2), range(2, 17, 2), [0, 4, 8, 12], range(8225, 8229))
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:3])
    Path("salvoslope.json").write_text(json.dumps(out) + "\n")
