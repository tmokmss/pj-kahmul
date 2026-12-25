import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from highstep import approach, base
from run import rows, run
from select_run import compact


def join(c):
    t, l, h, j, f = c
    v = bytearray(approach((3396, 16, l, h, t))[: 2 * j])
    for i in range(3396, j):
        if f == 1:
            v[2 * i] |= base[2 * i] & 128
        elif f == 2:
            v[2 * i] |= base[2 * (i + 3569 - j)] & 128
    return v + base[7138:]


def test(c):
    b = join(c)
    d = 3569 - c[3]
    r = next(rows(run(b[: 2 * (3686 - d)], False)))
    if not any(
        ",1648,56," in z and z.split(",")[4].strip() == "2" for z in r[-1].split("|")
    ):
        return
    a = next(rows(run(b, False)))
    return -a[1], a[2], a[3] // 512, r[7], c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = list(
        product(
            range(42, 48), range(47, 51), range(30, 35), range(3541, 3551), range(3)
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:4])
    Path(".local/highjoin").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        Path("highjoin.txt").write_text(compact(join(out[0][-1])))
