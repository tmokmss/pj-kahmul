import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from pulseverify import winner
from run import rows, run
from select_run import compact


def change(q):
    swap, n, d, i = q
    z = bytearray(winner)
    z[2 * 14481 + 1] &= 253
    z[2 * swap + 1] |= 2
    for k in range(i, i + n):
        z[2 * k] = (z[2 * k] & 192) | d
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = change(q)
    r = next(rows(run(z[:29060], False)))
    if r[16] != 222:
        return
    result = []
    if r[15] < 1184:
        a = list(rows(run(z).split("@ 14440 ", 1)[1]))
        start = next(k for k, t in enumerate(a) if t[16] == 222)
        result = [a[start][2], [t[15] for t in a[start : start + 5]], a[-1][:16]]
    return [r[15], q, result]


if __name__ == "__main__":
    assert change((14481, 0, 0, 14490)) == winner
    jobs = list(
        product(
            range(14475, 14490, 2), [2, 5, 10, 18], [1, 2, 4, 8], range(14484, 14502, 3)
        )
    )
    with ThreadPoolExecutor(2) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(bool(x[2]) for x in out), out[:1])
    Path("eyeclose-search.json").write_text(json.dumps(out) + "\n")
    full = [x for x in out if x[2] and x[2][-1][1] == 91 and x[2][-1][2] < 5872]
    if full:
        Path("eyeclose.txt").write_text(
            compact(change(min(full, key=lambda x: x[2][-1][2])[1]))
        )
