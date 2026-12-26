import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from ledgeexitcheck import record
from run import rows, run


def center(c):
    start, l, f, g, d = c
    b = bytearray(record[: 2 * start])
    for t in range(start, 816):
        mask = 1 if t < l or t == f or t >= g + 2 else 2
        if t in (start, d):
            mask = 8 | 64
        if t in (f, g):
            mask |= 128 | (8 if t == f else 0)
        b += keyboard(bytes([mask, 2 if t == f + 1 else 0]))
    return b


def test(c):
    b = center(c)
    p = next(rows(run(b, False)))
    if p[4] < 432 * 512 or p[7] != 50:
        return
    a = rows(run(b).split("@ 764 ", 1)[1])
    q = next((p for p in a if p[4] >= 432 * 512), None)
    if q:
        return [q[0], -(p[13] + 30 * (p[12] - 1)), c, p[:15]]


if __name__ == "__main__":
    jobs = list(
        product(
            range(750, 756),
            range(766, 780, 2),
            range(765, 774, 2),
            range(781, 802, 3),
            [0, 785, 792],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(
        len(jobs),
        len(out),
        len([r for r in out if r[1] <= -31]),
        out[:1],
        sorted(out, key=lambda x: x[1])[:1],
    )
    Path("centerfall-search.json").write_text(json.dumps(out) + "\n")
