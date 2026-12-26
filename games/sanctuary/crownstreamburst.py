import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownstreamend import finish
from keymap import keyboard
from run import rows, run
from select_run import compact


def burst(q):
    p, k, i, d, n = q
    v = bytearray(finish((p, k, 15959, 128)))
    v[2 * 16048 + 1] &= 252
    v[2 * i + 1] |= 2
    for j in range(16035, 16044, 3):
        if j >= i:
            v[2 * j] |= d
    return (
        bytes(v[:32088])
        + bytes([160 | d, 144, 0, 0, 0, 8]) * n
        + bytes(v[32088 + 2 * n :])
    )


def test(q):
    v = burst(q)
    r = next(rows(run(v, False)))
    return [r[1] != 91, r[2] if r[1] == 91 else r[15], q, r[:17]]


if __name__ == "__main__":
    jobs = list(
        product(
            [0, 1],
            [15947, 15958],
            [16035, 16038, 16041, 16044],
            [0, 1, 2, 4, 8],
            range(7),
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(not t[0] for t in out), out[:1])
    Path("crownstreamburst-search.json").write_text(json.dumps(out) + "\n")
    if not out[0][0] and out[0][1] < 5812:
        v = burst(out[0][2])
        assert keyboard(v) == v
        i = next(t[0] for t in rows(run(v)) if t[1] == 91)
        Path("crownstreamburst.txt").write_text(compact(v[: 2 * i]))
