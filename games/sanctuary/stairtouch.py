import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from select_run import compact
from splashface import b


def path(q):
    h, j, k, l = q
    a = bytearray(b)
    a[2 * 11851 : 2 * 11852] = encode("rjo")
    a[2 * 11849 : 2 * 11850] = encode("r")
    for i in range(12250, 12272):
        a[2 * i : 2 * i + 2] = encode("r" if i in (j, k) else "rjo")
    return (
        bytes(a[: 2 * 12100] + a[2 * (12100 + h) : 2 * 12292])
        + encode("r") * l
        + b[2 * 12297 :]
    )


def test(q):
    z = path(q)
    r = next(rows(run(z, False)))
    if r[1] != 88:
        return [-r[1], r[2], q, r[:19]]


if __name__ == "__main__":
    jobs = list(
        product([3, 4, 5], range(12251, 12255), range(12266, 12272), range(2, 8))
    )
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("stairtouch-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91 and out[0][1] < 5883:
        z = path(out[0][2])
        assert keyboard(z) == z
        Path("stairtouch.txt").write_text(compact(z))
