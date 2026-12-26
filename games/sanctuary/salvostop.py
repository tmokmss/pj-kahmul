import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import rows, run
from salvopair import pair
from select_run import compact


def stop(q):
    a, b, c, end = q
    v = bytearray(pair((a, b, c)))
    for i in range(end, 9484):
        v[2 * i] &= 127
        v[2 * i + 1] &= 127
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = stop(q)
    e = next(rows(run(v, False)))
    return [-e[1], e[2], q, e[:17]]


if __name__ == "__main__":
    pairs = [
        r[2][:2]
        for r in json.loads(Path("salvopair-search.json").read_text())
        if r[2][2] == 9485
    ]
    jobs = [
        (*p, c, end) for p, c, end in product(pairs, [9435, 9436], range(9449, 9470))
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(r[0] == -91 for r in out), out[:1])
    Path("salvostop-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("salvostop.txt").write_text(compact(stop(out[0][2])))
