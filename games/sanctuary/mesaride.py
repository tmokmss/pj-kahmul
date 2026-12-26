import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahurtnext import base
from run import rows, run


def ride(q):
    shot, i, n, d = q
    v = bytearray(base[: 2 * 9394])
    if shot:
        v[16372:16374] = bytes((129, 128))
    for k in range(9344, 9394):
        b = 64 * (i <= k < i + n)
        v[2 * k : 2 * k + 2] = bytes((1 | b | (d if b else 0), b))
    return bytes(v)


def test(q):
    r = next(rows(run(ride(q), False)))
    if r[7] < 41 or r[11] != 10 or "322,864,184,966,2" not in r[-1]:
        return
    return [-r[12], -r[13], q, r[:15]]


if __name__ == "__main__":
    jobs = list(product([0, 1], range(9354, 9382), range(1, 20), [0, 8]))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -3 for t in out), out[:1])
    Path("mesaride.json").write_text(json.dumps(out) + "\n")
