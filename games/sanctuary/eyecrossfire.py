import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from eyeweave import variants
from keymap import keyboard
from run import encode, rows, run
from select_run import compact


def aim(q):
    i, n, d = q
    z = bytearray(variants[1] + encode(".16"))
    offset = 15578 + (len(variants[1]) - len(variants[0])) // 2
    for k in range(i, i + n):
        t = offset + 3 * k if k >= 0 else offset + k
        z[2 * t] = (z[2 * t] & 240) | d
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    r = next(rows(run(aim(q), False)))
    return [-r[1], r[2], q, r[:17]]


if __name__ == "__main__":
    jobs = [
        (i, n, d)
        for i, n, d in product(range(-8, 28), [1, 2, 4, 8], [1, 2, 4, 8, 9, 10])
        if i + n <= 28
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(x[0] == -91 for x in out), out[:1])
    Path("eyecrossfire-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91 and out[0][1] < 5872:
        z = aim(out[0][2])
        stop = next(t[0] for t in rows(run(z)) if t[1] == 91)
        Path("eyecrossfire.txt").write_text(compact(z[: 2 * stop]))
