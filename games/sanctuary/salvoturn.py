import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import rows, run
from salvojump import jump


def turn(q):
    n, i, h = q
    v = bytearray(jump((n, 0, 8273, 8275)))
    for k in range(i, 8241):
        v[2 * k] = (v[2 * k] & 252) | (1 if k < i + h else 2)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = turn(q)
    r = next(rows(run(v[: 2 * 8244], False)))
    if not re.search(r"\|322,1584,200,\d+,2\b", r[-1]):
        return
    b = next(rows(run(v[: 2 * 8304], False)))
    return [abs(r[3] - 813346), q, r[:12], b[:12]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product([10, 12, 14], range(8228, 8241), range(1, 14))
        if sum(q[1:]) <= 8241
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[3][7] == 13 for r in out), out[:2])
    Path("salvoturn.json").write_text(json.dumps(out) + "\n")
