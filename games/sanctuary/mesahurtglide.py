import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from detach import keyboard, off, on
from mesahurtnext import base
from run import rows, run


def glide(q):
    i, n, swap, back, dir1 = q
    z = bytearray(base[: 2 * 9398])
    z[2 * swap + 1] |= dir1
    z[2 * back + 1] |= 3 - dir1
    for k in range(i + 1, 9398):
        z[2 * k] = 1
        z[2 * k + 1] &= 3
    for k in (i, i + n + 1):
        z[2 * k] |= 32
        z[2 * k + 1] |= 16
    z[2 * (i + n + 2) : 2 * (i + n + 2)] = on
    z[2 * (i + 1) : 2 * (i + 1)] = off
    return bytes(z)


def test(q):
    v = glide(q)
    assert keyboard(v) == v
    r = next(rows(run(v, False)))
    if (
        r[11] != 10
        or r[21] != 292
        or r[2] != 2582
        or not re.search(r"\|322,864,184,\d+,2\b", r[-1])
    ):
        return
    return [-r[12], -r[13], -r[7], q, r[:15]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(
            range(9343, 9346),
            range(1, 13),
            range(9343, 9349),
            range(9351, 9372, 3),
            [1, 2],
        )
        if q[3] > q[2] + 1
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -3 for t in out), out[:1])
    Path("mesahurtglide.json").write_text(json.dumps(out) + "\n")
