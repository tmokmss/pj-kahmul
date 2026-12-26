import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import rows, run
from salvoturn import turn
from select_run import compact


def prime(q):
    n, d, i, f = q
    v = bytearray(turn((n, 8241, 0)))
    v[2 * 8241 + 1] = 0
    v[2 * i + 1] = 1
    for k in range(8235, 8242 + d):
        x = 2 * (k >= 8241 + d) + 128 * (k >= f and (k - f) % 2 == 0)
        v[2 * k] = x
        v[2 * k + 1] = (v[2 * k + 1] & 1) | (x & 128)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = prime(q)
    r = next(rows(run(v[: 2 * 8320], False)))
    if r[7] != 13 or r[3] < 1740 * 512:
        return
    b = next(rows(run(v[: 2 * 8494], False)))
    e = next(rows(run(v, False))) if b[7] == 1 else b
    return [-e[1], abs(b[3] - 817456), q, b[:15], e[:17]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product([10, 12, 14], range(8), range(8235, 8242), range(8236, 8245))
        if q[3] > q[2]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:2])
    Path("salvoprime.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("salvoprime.txt").write_text(compact(prime(out[0][2])))
