import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from butelink import base, z
from keymap import keyboard
from run import rows, run
from select_run import compact


def aim(q):
    n, i, d = q
    v = bytearray((base, z)[n])
    v[2 * i] = (v[2 * i] & 67) | d
    v[2 * i + 1] = (v[2 * i + 1] & 127) | (d & 128)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = aim(q)
    r = next(rows(run(v[:21980], False)))
    if r[16] == 501 and r[7] == 24:
        a = next(rows(run(v, False)))
        return [-a[1], a[2], q, r[:18], a[:15]]


if __name__ == "__main__":
    jobs = [
        (n, i, d)
        for n, b in enumerate((base, z))
        for i in range(10338, 10566)
        for d in (0, 128, 132, 136)
        if b[2 * i] & 140 != d
    ]
    with ThreadPoolExecutor(2) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[0] == -91 for x in out), out[:1])
    Path("buteaim-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91 and out[0][1] < 5881:
        Path("buteaim.txt").write_text(compact(aim(out[0][2])))
