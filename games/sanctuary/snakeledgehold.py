import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from snakeledgefire import entry, rows, run


def hold(q):
    jump, lift, left, phase = q
    v = bytearray(entry)
    for k in range(100):
        b = 64 * (1 <= k <= jump or lift <= k < left - 1 or k >= left)
        d = 4 * (k == lift)
        f = 128 * (k % 2 == phase and not d)
        v += bytes((1 | b | d | f, b | f))
    return bytes(v)


def test(q):
    z = hold(q)
    r = next(rows(run(z, False)))
    m = re.search(r"\|322,1792,136,(\d+),(\d+)", r[-1])
    if not m or int(m[1]) == 1000:
        return
    return [int(m[1]), q, r[:15], m[2]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product([0, 3, 6, 9, 12, 15, 18], range(1, 23), range(14, 31), [0, 1])
        if (not q[0] or q[0] + 1 < q[1]) and q[1] + 1 < q[2]
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[3] == "2" for t in out), out[:1])
    Path("snakeledgehold.json").write_text(json.dumps(out) + "\n")
