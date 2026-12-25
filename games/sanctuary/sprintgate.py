import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from entrymatch import patterns
from run import encode, rows, run
from select_run import compact

base = encode(Path("highjoin.txt").read_text())


def approach(c):
    i, j, h, k, m = c
    return (
        base[:15744]
        + encode("rs") * i
        + encode("rjs") * j
        + encode("rs")
        + encode("rjs") * h
        + encode("rs") * k
        + encode("rjs") * m
        + encode("rs rjs50 rs20")
    )


def test(c):
    a = next(rows(run(approach(c), False)))
    if "500," in a[-1][:30] and a[2] < 4589:
        return a[2] - 4470, a[3], c


def join(z):
    t, x, c = z
    b = bytearray(approach(c)[: 2 * (7872 + t + 1)] + base[15984:])
    start = 8982 + t - 119
    for i, k in enumerate(patterns[x]):
        p = 2 * (start + i)
        b[p] = k | (b[p] & 128)
    return b


def check(z):
    b = join(z)
    t = 9020 + z[0] - 119
    r = next(rows(run(b[: 2 * t], False)))
    f = next(rows(run(b, False)))
    return -f[1], f[2], r[3], r[5], z


if __name__ == "__main__":
    cases = list(
        product(range(4), range(1, 5), range(45, 51), range(7, 23), range(1, 4))
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
        print(len(cases), len(out), out[:2], flush=True)
        hits = sorted(pool.map(check, [z for z in out if z[1] in patterns]))
    print(len(hits), hits[:3])
    Path(".local/sprintgate").write_text(json.dumps([out, hits]))
    if hits and hits[0][0] == -91:
        Path("sprintgate.txt").write_text(compact(join(hits[0][-1])))
