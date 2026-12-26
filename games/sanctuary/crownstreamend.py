import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownstreambat import bat
from keymap import keyboard
from run import rows, run
from select_run import compact

bases = [bat((14229, 14955, 128)), bat((14229, 14961, 132))]


def finish(q):
    p, k, j, d = q
    v = bytearray(bases[p])
    v[2 * 15956 + 1] &= 252
    v[2 * k + 1] |= 1
    v[2 * j] = (v[2 * j] & 115) | d
    v[2 * j + 1] = (v[2 * j + 1] & 127) | (d & 128)
    return bytes(v)


def test(q):
    v = finish(q)
    r = next(rows(run(v, False)))
    return [r[1] != 91, r[2] if r[1] == 91 else r[15], q, r[:17]]


if __name__ == "__main__":
    jobs = list(
        product([0, 1], range(15944, 15960), range(15948, 15960), [0, 128, 132, 136])
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(not t[0] for t in out), out[:1])
    Path("crownstreamend.json").write_text(json.dumps(out) + "\n")
    if not out[0][0] and out[0][1] < 5812:
        v = finish(out[0][2])
        assert keyboard(v) == v
        i = next(t[0] for t in rows(run(v)) if t[1] == 91)
        Path("crownstreamend.txt").write_text(compact(v[: 2 * i]))
