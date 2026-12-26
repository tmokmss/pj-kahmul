import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitjetcheck import best
from run import rows, run


def dive(q):
    a, b, phase = q
    z = bytearray(best)
    for i in range(a, 14316):
        f = 128 * (i >= b and i % 2 == phase)
        z[2 * i] = (z[2 * i] & 127) | f
        z[2 * i + 1] = (z[2 * i + 1] & 127) | f
    return bytes(z)


def test(q):
    v = dive(q)
    r = next(rows(run(v[:29300], False)))
    if r[16] < 100 or not r[7]:
        return
    return [-r[16], -r[7], q, r[:19]]


if __name__ == "__main__":
    jobs = list(product(range(14272, 14300, 2), range(14299, 14316), [0, 1]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("crowndive.json").write_text(json.dumps(out) + "\n")
