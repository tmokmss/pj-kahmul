import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from breachloot import best
from run import rows, run


def burst(q):
    start, end, d, phase = q
    v = bytearray(best)
    for i in range(start, end):
        fire = 128 if phase >= 0 and i % 2 == phase else 0
        v[2 * i] = (v[2 * i] & 115) | d | fire
        v[2 * i + 1] = (v[2 * i + 1] & 127) | fire
    return bytes(v)


def test(q):
    r = next(rows(run(burst(q)[: 2 * 9388], False)))
    if re.search(r"\|322,864,184,\d+,2\b", r[-1]) and r[11:15] == [10, 3, 0, 26]:
        return [q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = {
        burst(q)[18560:18700]: q
        for q in product(range(9280, 9336), range(9300, 9349, 2), [0, 4, 8], [-1, 0, 1])
        if q[1] > q[0] + 1 and (q[3] >= 0 or not q[2])
    }
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, jobs.values())))
    print(len(jobs), len(out), out[:2])
    Path("breachburst.json").write_text(json.dumps(out) + "\n")
