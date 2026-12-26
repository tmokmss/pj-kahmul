import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from eyeascent import base
from keymap import keyboard
from run import rows, run
from select_run import compact


def aim(q):
    i, n, d = q
    z = bytearray(base)
    for k in range(i, i + n):
        z[k * 2] = (z[k * 2] & 243) | d
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = aim(q)
    t = next(rows(run(z[:29606], False)))
    if t[7] != 18:
        return
    r = next(rows(run(z, False)))
    return [-r[1], r[2], q, t[:17], r[:17]]


if __name__ == "__main__":
    jobs = [
        (i, n, d)
        for i, n, d in product(range(14534, 14775, 2), [1, 4, 8, 16], [0, 4, 8])
        if i + n <= 14776
        and any(base[k * 2] & 128 and base[k * 2] & 12 != d for k in range(i, i + n))
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[0] == -91 for x in out), out[:1])
    Path("eyedevil-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("eyedevil.txt").write_text(compact(aim(out[0][2])))
