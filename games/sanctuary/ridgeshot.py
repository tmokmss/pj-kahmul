import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from ridgeentry import base, enter
from run import rows, run
from select_run import compact


def change(q):
    i, d = q
    z = bytearray(enter(base))
    z[2 * i] |= 128 + d
    z[2 * i + 1] |= 128
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    r = next(rows(run(change(q), False)))
    return [-r[1], r[2], q, r[:15]]


if __name__ == "__main__":
    jobs = list(
        product([*range(6632, 6639), *range(6857, 6910), *range(7130, 7193)], (0, 4, 8))
    )
    with ThreadPoolExecutor(2) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("ridgeshot-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91 and out[0][1] < 5881:
        Path("ridgeshot.txt").write_text(compact(change(out[0][2])))
