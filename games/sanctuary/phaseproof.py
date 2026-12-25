import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from bypassproof import b
from phaseshot import shot
from run import encode, rows, run

new = encode(Path("phaseshot.txt").read_text())


def test(c):
    if isinstance(c, int):
        return c, *[next(rows(run(v, False, seed=c)))[:8] for v in (b, new)]
    v = bytearray(new)
    for t in (10100, 10106, 10112):
        v[2 * t] = 0
    for t, d in zip((10100, 10106, 10112), c, strict=True):
        v[2 * (t + d)] = 132
    if c == (0, 0, 0):
        assert v == new
    return c, next(rows(run(v, False)))[:8]


if __name__ == "__main__":
    controls = []
    for n in range(5):
        v = shot((0, 10100, n, 4))
        a = list(rows(run(v)))
        assert n != 3 or v[: len(new)] == new
        controls.append(
            [
                n,
                a[10720][:17],
                [
                    (r[0], r[14])
                    for r in a[10720:10759]
                    if r[11] == 10 and r[14] != a[r[0] - 1][14]
                ],
                a[-1][:8],
            ]
        )
    with ThreadPoolExecutor(5) as pool:
        checks = list(pool.map(test, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(test, range(198001, 198129)))
    print(Counter((r[1], r[2]) for c, r in checks))
    print(Counter((x[1], y[1]) for _, x, y in seeds))
    Path("phaseproof.json").write_text(
        json.dumps({"controls": controls, "checks": checks, "seeds": seeds}) + "\n"
    )
