import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from blastarcseed import control
from keymap import keyboard
from run import rows, run
from select_run import compact


def aim(q):
    seed, i, d = q
    v = bytearray(inputs[seed])
    v[2 * i] = (v[2 * i] & 243) | d
    return bytes(v)


def test(q):
    v = aim(q)
    r = next(rows(run(v[: 2 * 10992], False)))
    if r[16] == 501:
        a = next(rows(run(v, False)))
        return [-a[1], a[2], q, r[:18], a[:15]]


inputs = [
    control(q)
    for s, t, q, r in json.loads(Path("blastarcseed-search.json").read_text())
    if s == -88
]
if __name__ == "__main__":
    jobs = [
        (n, i, d)
        for n, v in enumerate(inputs)
        for i in range(10564, 10991)
        for d in (0, 4, 8)
        if v[2 * i] & 192 == 0
        and v[2 * i + 2] & 128
        and v[2 * i] & 12 != d
        and not v[2 * i + 1] & 8
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("blastpressaim-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        v = aim(out[0][2])
        assert keyboard(v) == v
        Path("blastpressaim.txt").write_text(compact(v))
