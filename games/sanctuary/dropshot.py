import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from archshock import brake
from keymap import keyboard
from run import rows, run
from select_run import compact

sources = {}
for q, k, _, _ in json.loads(Path("dropalign.json").read_text()):
    sources.setdefault(k[3], q)


def change(q):
    x, i, d = q
    z = bytearray(brake(sources[x]))
    z[i * 2] = (z[i * 2] & 115) | d
    z[i * 2 + 1] = (z[i * 2 + 1] & 127) | (d & 128)
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = change(q)
    r = next(rows(run(z[:21950], False)))
    if r[16] == 501:
        a = next(rows(run(z, False)))
        return [-a[1], a[2], q, r[:18], a[:16]]


if __name__ == "__main__":
    jobs = [
        (x, i, d)
        for x in (81774, 82606)
        for i in range(10336, 10559)
        for d in (0, 128, 132, 136)
        if brake(sources[x])[2 * i] & 140 != d
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("dropshot-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("dropshot.txt").write_text(compact(change(out[0][2])))
