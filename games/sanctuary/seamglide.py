import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run
from select_run import compact

base = encode(Path("seamboost.txt").read_text())


def glide(c):
    h, d, j, p = c
    v = bytearray(base[: 2 * (4413 - d)])
    for i in range(4313, 4385 - d):
        v[2 * i] = (
            1 + 64 * (i < 4313 + h or i >= 4360 - d + j) + 128 * ((i + p) % 2 == 0)
        )
    v[2 * (4385 - d) :] = base[8770:8826]
    return v


def test(c):
    v = glide(c)
    r = next(rows(run(v, False)))
    dist = abs(r[3] - 724946) + abs(r[4] - 85616)
    if dist < 4000 and r[7] and r[8] == 50:
        e = next(rows(run(v + base[8826:], False)))
        return -e[1], e[2], dist, r[3:9], c


if __name__ == "__main__":
    cases = list(product(range(1, 21), range(1, 21), range(-4, 5), range(2)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/seamglide").write_text(json.dumps(out))
    if out and out[0][0] == -91 and out[0][1] < 6473:
        Path("seamglide.txt").write_text(compact(glide(out[0][-1]) + base[8826:]))
