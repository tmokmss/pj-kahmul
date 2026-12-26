import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from breachfire import fire
from run import rows, run


def launch(q):
    j, h, b, f = q
    v = bytearray(fire((min(f - 2, 9348), f, f + 4)))
    for k in range(9325, 9338):
        for i in (2 * k, 2 * k + 1):
            v[i] = (v[i] & 191) + 64 * (j <= k < j + h or k >= b)
    return bytes(v)


def test(q):
    v = launch(q)
    r = next(rows(run(v[: 2 * 9388], False)))
    if not re.search(r"\|322,864,184,\d+,2\b", r[-1]):
        return
    a = list(rows(run(v[: 2 * 9392]).split("@ 9368 ", 1)[1]))
    p = next(t for t in a if re.search(r"\|322,864,184,\d+,2\b", t[-1]))
    return [-a[-1][12], p[2], q, a[-1][:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product(
            range(9325, 9330), range(1, 6), range(9327, 9338), range(9340, 9353)
        )
        if q[0] + q[1] < q[2]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -3 for r in out), out[:2])
    Path("breachlaunch.json").write_text(json.dumps(out) + "\n")
