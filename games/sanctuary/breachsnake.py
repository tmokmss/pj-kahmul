import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path

from breachloot import best
from run import rows, run


def snake(q):
    i, j = q
    v = bytearray(best)
    v[2 * i + 1] |= 2
    if j == 9348:
        v[2 * j + 1] = 66
    else:
        v[2 * j + 1] |= 1
    return bytes(v)


def test(q):
    r = next(rows(run(snake(q)[: 2 * 9388], False)))
    if re.search(r"\|322,864,184,\d+,2\b", r[-1]):
        return [-r[12], -r[13], q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (i, j) for i, j in combinations(range(9284, 9349), 2) if j != 9347 and i + 1 < j
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("breachsnake.json").write_text(json.dumps(out) + "\n")
