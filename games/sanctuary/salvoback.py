import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import rows, run
from salvojump import jump
from select_run import compact


def back(q):
    n, d, i, h = q
    v = bytearray(jump((n, d, 8273, 8275)))
    for k in range(i, i + h):
        v[2 * k] = (v[2 * k] & 252) | 1
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = back(q)
    r = next(rows(run(v[: 2 * 8304], False)))
    if r[7] != 13 or r[3] < 1700 * 512:
        return
    b = next(rows(run(v[: 2 * 8494], False)))
    e = next(rows(run(v, False))) if b[7] == 1 else b
    return [-e[1], abs(b[3] - 817456), q, b[:15], e[:17]]


if __name__ == "__main__":
    jobs = list(product([10, 14], [0, 2, 4], range(8242, 8296, 2), [1, 2, 4, 6]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("salvoback.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("salvoback.txt").write_text(compact(back(out[0][2])))
