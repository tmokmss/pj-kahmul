import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from buterng import pause
from keymap import keyboard
from run import rows, run
from select_run import compact

base = pause((2, 9765, 9785, 9718, 4))


def change(q):
    i, n = q
    z = bytearray(base)
    for k in range(i - 2, i + n - 2):
        z[2 * k] &= 127
        z[2 * k + 1] &= 127
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = change(q)
    r = next(rows(run(z, False)))
    return [q, r[1], r[2], r[7], r[15]]


if __name__ == "__main__":
    jobs = list(product(range(10450, 10597, 2), [2, 4, 6, 10, 16, 24, 36, 50]))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(pool.map(test, jobs), key=lambda x: (-x[1], x[2]))
    print(len(jobs), sum(x[1] == 91 for x in out), out[:2])
    Path("butepress-search.json").write_text(json.dumps(out) + "\n")
    if out[0][1] == 91 and out[0][2] < 5882:
        Path("butepress.txt").write_text(compact(change(out[0][0])))
