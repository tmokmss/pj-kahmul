import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from arcgate import base
from run import rows, run
from select_run import compact


def carry(c):
    t, w, k, phase = c
    b = bytearray(base)
    if w:
        b[2 * t + 1] = w
        b[2 * (t + k) + 1] = 3 - w
    for i in range(t, 9850):
        b[2 * i] &= 127
        if i < 9846 and (i + phase) % 2 == 0:
            b[2 * i] |= 128
    return b


def test(c):
    b = carry(c)
    r = next(rows(run(b[:19700], False)))
    if r[16] == 222 and r[15] < 1188:
        a = next(rows(run(b[:19694], False)))
        e = next(rows(run(b, False)))
        return r[15], a[16], e[1], e[2], c


def control(t):
    b = bytearray(base[:19700])
    for i in range(t, 9850):
        b[2 * i] &= 127
    return [(r[0], r[15], r[16]) for r in rows(run(b)) if r[0] >= 9845]


if __name__ == "__main__":
    cases = list(product(range(9806, 9846), [1, 2], [2, 4, 6, 8, 12, 16, 24], range(2)))
    cases = [c for c in cases if c[0] + c[2] <= 9846] + [
        (t, 0, 0, p) for t in range(9806, 9846) for p in range(2)
    ]
    controls = {t: control(t) for t in range(9842, 9851)}
    print(controls[9846], controls[9847], flush=True)
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[1:3] for z in out), out[:1])
    Path("formcarry.json").write_text(
        json.dumps({"cases": len(cases), "controls": controls, "results": out}) + "\n"
    )
    if out:
        Path("formcarry.txt").write_text(compact(carry(out[0][-1])[:19700]))
