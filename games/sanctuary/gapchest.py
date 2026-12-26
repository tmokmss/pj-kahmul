import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gapcarry import v
from gaplink import link
from keymap import keyboard
from run import rows, run
from select_run import compact

prefix = link((484, 0, -3))


def chest(c):
    a, j, n, h = c
    b = bytearray(prefix[: 2 * a])
    for i in range(a, j + n + h + 2):
        d = 2 if i < j + n else 4
        u = 64 if i >= j and i not in (j + n, j + n + h + 1) else 0
        b += keyboard(bytes([d | u | (128 if i % 2 == 0 else 0), 0]))
    return b + v[2 * 9866 :]


def test(c):
    b = chest(c)
    offset = (len(b) - len(v)) // 2
    r = next(rows(run(b[: 2 * (9995 + offset)], False)))
    if r[4] > 22 * 512 or not 495 * 512 < r[3] < 530 * 512:
        return
    q = next(rows(run(b, False)))
    return [-q[1], q[2], c, offset, r[:15], q[:15]]


if __name__ == "__main__":
    jobs = list(
        product([9763, 9766, 9769], range(9769, 9774), range(27, 42), range(32, 41))
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("gapchest-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("gapchest.txt").write_text(compact(chest(out[0][2])))
