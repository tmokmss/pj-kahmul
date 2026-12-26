import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gateburst import burst
from keymap import keyboard
from pressglide import record
from run import rows, run


def phase(q):
    u, i, j, n = q
    if u:
        v = burst((u, 18 - u if u == 16 else 1, i, j))
    else:
        v = bytearray(record)
        for t in range(11661, 11702):
            v[2 * t : 2 * t + 2] = bytes([193, 192] if t in (i, j) else [65, 64])
    for t in range(11639 - 2 * n, 11639, 2):
        v[2 * t : 2 * t + 2] = bytes([1, 0])
    assert keyboard(v) == v
    return v


def test(q):
    v = phase(q)
    p = next(rows(run(v[: 2 * (12052 if q[0] else 12047)], False)))
    hp = {
        int(x.split(",")[1]): int(x.split(",")[3])
        for x in p[-1].split(" |")
        if x.startswith(("322,336,", "322,368,"))
    }
    if hp.get(336, 1000) > 988 or p[7] < 27:
        return
    return [max(hp.values()), hp[336], hp[368], q, p[:10]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (u, i, j, n)
        for u, i, j, n in product(
            (0, 16, 18), range(11662, 11676, 2), range(11676, 11693), range(10)
        )
        if j - i >= 11
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    Path("gatephase.json").write_text(json.dumps(out) + "\n")
    print(len(jobs), len(out), out[:2])
