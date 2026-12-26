import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahurtglide import glide
from run import rows, run

base = glide((9343, 1, 9343, 9351, 1))


def brake(q):
    i, n, d = q
    v = bytearray(base)
    for k in range(i, i + n):
        v[2 * k] = (v[2 * k] & 252) | d
    return bytes(v)


def test(q):
    r = next(rows(run(brake(q), False)))
    if r[11] != 10 or r[2] != 2582 or "322,864,184,966,2" not in r[-1]:
        return
    return [-r[12], -r[13], q, r[:15]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(range(9562, 9608), range(1, 21), [0, 2])
        if q[0] + q[1] <= 9614
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -3 for t in out), out[:1])
    Path("mesahurtbrake.json").write_text(json.dumps(out) + "\n")
