import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import rows, run
from salvoprime import prime
from select_run import compact


def hop(q):
    n, d, i, h = q
    v = bytearray(prime((n, d, 8241, 8242)))
    for k in range(i, i + h):
        v[2 * k] |= 64
        v[2 * k + 1] |= 64
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = hop(q)
    r = next(rows(run(v[: 2 * 8320], False)))
    if r[7] != 13 or r[3] < 1740 * 512:
        return
    b = next(rows(run(v[: 2 * 8494], False)))
    e = next(rows(run(v, False))) if b[7] == 1 else b
    return [-e[1], abs(b[3] - 817456), q, b[:15], e[:17]]


if __name__ == "__main__":
    jobs = list(product([10, 12, 14], range(7), range(8235, 8253), [1, 3, 6]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:2])
    Path("salvohop.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("salvohop.txt").write_text(compact(hop(out[0][2])))
