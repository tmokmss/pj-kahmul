import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from bypassdouble import base
from run import encode, rows, run

b = encode(Path("bypassdouble.txt").read_text())


def measure(v):
    a = list(rows(run(v)))
    return [a[i][:11] for i in (1112, 1114, 1123, 1183) if i < len(a)] + [a[-1][:8]]


def test(c):
    if isinstance(c, int):
        return c, *[
            [
                next(rows(run(v[: 2 * t], False, seed=c)))[:15],
                next(rows(run(v, False, seed=c)))[:8],
            ]
            for v, t in [(base, 1669), (b, 1504)]
        ]
    x, y, z = c
    v = bytearray(b)
    w = bytearray(b)
    for i in range(1099, 1113):
        v[2 * i] = (
            194
            if 1104 + x <= i < 1108 + y
            else 200
            if i == 1109 + z
            else 129
            if i >= 1108 + y
            else 130
        )
    for i in range(1111, 1128):
        w[2 * i] = (
            129
            if i < 1113 + x
            else 200
            if i == 1113 + x
            else 130
            if i < 1123 + y
            else 194
        )
    for i in range(1169, 1176):
        w[2 * i] = 194 if i < 1172 + z else 2 + 128 * ((i - 1172) % 2 == 0)
    if c == (0, 0, 0):
        assert v == w == b
    return c, *[next(rows(run(q, False)))[:8] for q in (v, w)]


if __name__ == "__main__":
    controls = []
    for left, right in product([200, 136, 192, 128], repeat=2):
        v = bytearray(b)
        v[2218] = left
        v[2226] = right
        controls.append([left, right, measure(v)])
    with ThreadPoolExecutor(5) as pool:
        checks = list(pool.map(test, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(test, range(196001, 196129)))
    print([(l, r, a[-1][1:3]) for l, r, a in controls])
    for i in (1, 2):
        print(Counter(z[i][2] for z in checks if z[i][1] == 91))
    print(
        Counter(
            (a[0][1], d[0][1], a[0][2] - d[0][2], a[1][1], d[1][1]) for _, a, d in seeds
        )
    )
    Path("bypassproof.json").write_text(
        json.dumps({"controls": controls, "timing": checks, "seeds": seeds}) + "\n"
    )
