import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from pulseverify import winner
from run import encode, rows, run
from select_run import compact


def change(q):
    start, n, d, mask = q
    z = bytearray(winner[: 2 * start])
    for k in range(start, start + n):
        direction = d if k % 2 else winner[2 * k] & 15
        if (mask >> (k % 4)) & 1:
            z += keyboard(bytes((160 | direction, 0)) + encode(". e"))
        else:
            z += winner[2 * k : 2 * k + 2]
    z += winner[2 * (start + n) :]
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = change(q)
    r = next(rows(run(z[: 2 * (14530 + (len(z) - len(winner)) // 2)], False)))
    if r[16] != 222:
        return
    result = []
    if r[15] <= 1184:
        a = list(rows(run(z).split("@ 14455 ", 1)[1]))
        start = next(k for k, t in enumerate(a) if t[16] == 222)
        result = [a[start][2], [t[15] for t in a[start : start + 5]], a[-1][:16]]
    return [r[15], q, result]


if __name__ == "__main__":
    jobs = [
        (i, 14500 - i, d, m)
        for i, d, m in product(range(14482, 14500, 2), [1, 2, 4, 8], range(1, 16))
    ]
    with ThreadPoolExecutor(2) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(bool(x[2]) for x in out), out[:1])
    Path("eyelinger-search.json").write_text(json.dumps(out) + "\n")
    full = [x for x in out if x[2] and x[2][-1][1] == 91 and x[2][-1][2] < 5872]
    if full:
        Path("eyelinger.txt").write_text(
            compact(change(min(full, key=lambda x: x[2][-1][2])[1]))
        )
