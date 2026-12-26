import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from breachlaunch import launch
from keymap import keyboard
from run import rows, run


def pickup(q):
    f, last, shift, n = q
    v = bytearray(launch((9325, 1, 9327, f)))
    for i in range(9361, 9377):
        for k in [2 * i, 2 * i + 1]:
            v[k] = (v[k] & 191) + 64 * (i < last)
    for i in range(shift, shift + n):
        v[2 * i] = (v[2 * i] & 252) | 2
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = pickup(q)
    r = next(rows(run(v[: 2 * 9393], False)))
    if r[11:15] != [10, 3, 0, 26] or not re.search(r"\|322,864,184,\d+,2\b", r[-1]):
        return
    return [abs(r[3] - 524000), q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(
        product([9351, 9352], range(9361, 9378), range(9361, 9388, 3), [0, 2, 5, 8])
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("breachxp.json").write_text(json.dumps(out) + "\n")
