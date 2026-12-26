import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownstreamend import finish
from keymap import keyboard
from run import rows, run
from select_run import compact


def shift(q):
    p, k, i, d = q
    v = bytearray(finish((p, k, 15959, 128)))
    v[2 * i] = (v[2 * i] & 252) | d
    return bytes(v)


def test(q):
    v = shift(q)
    r = next(rows(run(v, False)))
    return [r[1] != 91, r[2] if r[1] == 91 else r[15], q, r[:17]]


if __name__ == "__main__":
    jobs = list(
        product(
            [0, 1], [15947, 15951, 15954, 15956, 15957], range(15916, 15960), [0, 1, 2]
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(not t[0] for t in out), out[:1])
    Path("crownstreamshift-search.json").write_text(json.dumps(out) + "\n")
    if not out[0][0] and out[0][1] < 5812:
        v = shift(out[0][2])
        assert keyboard(v) == v
        i = next(t[0] for t in rows(run(v)) if t[1] == 91)
        Path("crownstreamshift.txt").write_text(compact(v[: 2 * i]))
