import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from ninefinishcheck import keyboard, nine, rows, run


def step(q):
    first, delay, release, end = q
    i, j, stop = (13963, 13985, 14014) if first else (14360, 14378, 14409)
    v = bytearray(nine[: 2 * (stop + 4)])
    v[2 * i] |= 32
    v[2 * i + 1] |= 16
    v[2 * (i + 1) : 2 * (i + 2)] = (
        bytes.fromhex("00000008") + bytes.fromhex("0200") * delay
    )
    shift = 1 + delay
    v[2 * (j + shift) : 2 * (j + shift + 1)] = bytes.fromhex("4240")
    v[2 * (j + shift + release) : 2 * (j + shift + release + 1)] = bytes.fromhex("0200")
    if not first:
        v[2 * (14400 + shift) :] = (
            bytes.fromhex("4240") * (3 + end)
            + bytes.fromhex("0200") * (5 - end)
            + bytes.fromhex("0800") * 4
        )
    assert keyboard(v) == v
    a = list(rows(run(v)))
    e = next((r for r in a[i:] if r[-1].startswith("Running(")), None)
    return [q, a[i + 3][:9], e[:9] if e else None]


if __name__ == "__main__":
    jobs = [
        (f, d, r, e)
        for f, d, r in product([0, 1], range(3), range(-4, 5))
        for e in ([0] if f else range(-3, 5))
    ]
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(step, jobs))
    Path("ninestep.json").write_text(json.dumps(out) + "\n")
    for f in [1, 0]:
        print(min((p[2][2], p) for p in out if p[0][0] == f and p[2]), flush=True)
