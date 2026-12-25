import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from relaypress import keyboard, rows, run, shoot, v
from run import encode
from speedlimits import v as old

w = encode(Path("relaypress.txt").read_text())


def inspect(c):
    b, _h, _e, k = c
    a = shoot(c)
    if k == -1:
        a[2 * 6158 : 2 * 6175] = v[2 * 6158 : 2 * 6175]
    if b == 0:
        a[2 * 6065 : 2 * 6156] = v[2 * 6065 : 2 * 6156]
    assert keyboard(a) == a
    log = list(rows(run(a[: 2 * 6240])))
    t = next((p[0] for p in log[6100:] if p[16] == 501), None)
    out = None
    if t:
        keys = a[: t * 2] + v[2 * 6183 :]
        if c == (6072, 4, 6129, 1):
            assert keys[: len(w)] == w
        out = next(rows(run(keys, False)))[:9]
    return c, t, log[6174][15], out


def timing(c):
    a = bytearray(w + bytes(240))
    for i in [4780, 4819, 4823]:
        a[2 * i] &= 123
        a[2 * i + 1] &= 127
    for i, t in enumerate(c):
        a[2 * t] |= 132 if i == 0 else 128
        a[2 * t + 1] |= 128
    assert keyboard(a) == a
    r = next(rows(run(a, False)))
    return c, r[1], r[2]


def seed(s):
    return [next(rows(run(a, False, seed=s)))[:9] for a in (old, w)]


if __name__ == "__main__":
    data = {"control": [inspect(c) for c in product([0, 6072], [4], [6129], [-1, 1])]}
    print(data, flush=True)
    with ThreadPoolExecutor(5) as pool:
        data["shots"] = list(
            pool.map(
                timing, product(range(4778, 4783), range(4817, 4822), range(4821, 4826))
            )
        )
        data["jump"] = list(
            pool.map(
                inspect, product(range(6070, 6075), range(2, 7), range(6127, 6132), [1])
            )
        )
        data["seeds"] = {
            s: r
            for s, r in zip(
                range(228101, 228165), pool.map(seed, range(228101, 228165))
            )
        }
    print(
        Counter(t for c, s, t in data["shots"] if s == 91),
        Counter(q[2] for c, t, h, q in data["jump"] if q and q[1] == 91),
        Counter((a[1], b[1]) for a, b in data["seeds"].values()),
    )
    Path("relayproof.json").write_text(json.dumps(data) + "\n")
