import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import rows, run
from salvostop import stop
from select_run import compact

start = stop((9414, 9418, 9435, 9456))


def save(q):
    i, d = q
    v = bytearray(start)
    v[2 * i] = (v[2 * i] & 115) | d
    v[2 * i + 1] = (v[2 * i + 1] & 127) | (d & 128)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = save(q)
    e = next(rows(run(v, False)))
    if e[1] == 91:
        return [e[2], q, e[:17]]


if __name__ == "__main__":
    a = list(rows(run(start)))
    shots = [r[0] - 1 for r in a[9440:15950] if r[11] == 10 and r[14] < a[r[0] - 1][14]]
    jobs = sorted(
        {
            (i + j, d)
            for i, j, d in product(shots, range(-3, 4), [0, 128, 132, 136])
            if start[2 * (i + j)] & 140 != d
        }
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("salvosave-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] < 5817:
        Path("salvosave.txt").write_text(compact(save(out[0][1])))
