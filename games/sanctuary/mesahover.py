import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahurteye import base
from run import rows, run


def hover(q):
    i, n, period, m = q
    v = bytearray(base)
    for t in range(11494, 11532):
        b = 64 * (t < 11494 + n or (t >= i and (t - i) % period < m))
        v[2 * t] = v[2 * t] & 191 | b
        v[2 * t + 1] = v[2 * t + 1] & 191 | b
    return bytes(v)


def test(q):
    v = hover(q)
    r = next(rows(run(v[: 2 * 11571], False)))
    if r[7] < 22:
        return
    return [r[15], q, r[:17]]


if __name__ == "__main__":
    jobs = list(product(range(11500, 11532), [0, 1, 2], range(3, 18), [1, 2]))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("mesahover.json").write_text(json.dumps(out) + "\n")
