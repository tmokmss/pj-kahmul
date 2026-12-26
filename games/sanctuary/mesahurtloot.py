import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahurtnext import base
from run import rows, run


def loot(q):
    i, n, phase, d = q
    v = bytearray(base)
    v[2 * i + 1] |= 2
    v[2 * (i + n) + 1] |= 1
    for k in range(i + 1, i + n + 1):
        f = 128 * (k % 2 == phase)
        v[2 * k] = (v[2 * k] & 115) | f | d
        v[2 * k + 1] = (v[2 * k + 1] & 127) | f
    return bytes(v)


def test(q):
    r = next(rows(run(loot(q)[: 2 * 9400], False)))
    if r[11] != 10 or "322,864,184,966,2" not in r[-1]:
        return
    return [-r[12], -r[13], q, r[:15]]


if __name__ == "__main__":
    jobs = list(product(range(9343, 9368), range(2, 21, 2), [0, 1], [0, 4, 8]))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -3 for t in out), out[:1])
    Path("mesahurtloot.json").write_text(json.dumps(out) + "\n")
