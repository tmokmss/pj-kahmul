import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from breachjump import base
from keymap import keyboard
from run import rows, run


def fire(q):
    swap, i, j = q
    v = bytearray(base)
    for k in range(9338, 9359):
        f = (k < swap and base[2 * k] & 128) or (128 if k in (i, j) else 0)
        v[2 * k] = 65 + f
        v[2 * k + 1] = 64 + f + (k == swap)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = fire(q)
    r = next(rows(run(v[: 2 * 9388], False)))
    if not re.search(r"\|322,864,184,\d+,2\b", r[-1]):
        return
    a = list(rows(run(v[: 2 * 9392]).split("@ 9368 ", 1)[1]))
    p = next(t for t in a if re.search(r"\|322,864,184,\d+,2\b", t[-1]))
    return [-a[-1][12], p[2], q, a[-1][:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert fire((9348, 9352, 9356)) == base
    jobs = [
        q
        for q in product(range(9338, 9353), range(9340, 9353), range(9344, 9359))
        if q[0] < q[1] and q[2] >= q[1] + 4
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -3 for r in out), out[:2])
    Path("breachfire.json").write_text(json.dumps(out) + "\n")
