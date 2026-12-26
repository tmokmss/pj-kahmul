import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from mesafinish import aim, offset
from run import rows, run
from select_run import compact


def masks():
    states = {(475952, 0): 0}
    for i in range(9390, 9415):
        layer = {}
        for (x, v), mask in states.items():
            for left in (0, 1):
                if i <= 9405:
                    speed = v + 34 if left else max(0, v - 51)
                else:
                    speed = v + 32 * left
                pos = x - (speed if speed > 51 else 0)
                if pos >= 403944 + 44 * 1535:
                    layer.setdefault((pos, speed), 2 * mask + left)
        states = layer
    found = {}
    for (x, _), mask in states.items():
        pos = x - 44 * 1535
        if 403944 <= pos <= 403968:
            found.setdefault(pos, mask)
    return found


def adjust(q):
    n, wait, advance, mask = q
    z = bytearray(aim(((n, wait, advance), 9749, 9768)))
    for k in range(9390, 9415):
        i = 2 * (k - 1 + offset - advance)
        z[i] = (z[i] & 254) | ((mask >> (9414 - k)) & 1)
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = adjust(q)
    r = next(rows(run(z[: 2 * (10170 + offset - q[2])], False)))
    if not any(
        t.startswith("322,336,184,") and t.strip().endswith(",2")
        for t in r[-1].split("|")
    ):
        return
    e = next(rows(run(z, False)))
    return [-e[1], e[2], q, r[:15], e[:18]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(product([0, 3, 5, 7], [10, 14, 18], range(4, 9), masks().values()))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("mesaband-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("mesaband.txt").write_text(compact(adjust(out[0][2])))
