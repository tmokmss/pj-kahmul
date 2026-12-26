import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from mesarange import shot
from run import rows, run
from select_run import compact


def move(q):
    second, cut, i, n = q
    b = bytearray(shot((9132, 9137, second)))
    for k in range(i, i + n):
        b[2 * k] &= 127
        b[2 * k + 1] &= 127
    return bytes(b[: 2 * 9360] + b[2 * (9360 + cut) :])


def test(q):
    z = move(q)
    r = next(rows(run(z, False)))
    if r[1] != 82:
        return [-r[1], r[2], q, r[:19]]


if __name__ == "__main__":
    jobs = list(
        product(range(9141, 9144), range(1, 4), range(9692, 9732, 2), [0, 2, 6, 10])
    )
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("mesahandoff-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91 and out[0][1] < 5882:
        z = move(out[0][2])
        assert keyboard(z) == z
        Path("mesahandoff.txt").write_text(compact(z))
